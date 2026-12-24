"""OLS regression: did change in open defecation follow change in basic sanitation?

Run from anywhere:  python src/regression_model.py
The full output is saved as report/regression_summary.txt.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm

ROOT = Path(__file__).resolve().parent.parent
raw = pd.read_csv(ROOT / 'data' / 'dhs_sanitation_raw.csv')

df = raw[['SurveyYear', 'IndicatorId', 'CharacteristicLabel', 'Value', 'DenominatorWeighted']].copy()

# States have ".." before their names; zones don't
df['is_state'] = df['CharacteristicLabel'].str.startswith('..')
df['area'] = df['CharacteristicLabel'].str.replace('..', '', regex=False)

# Short, readable indicator names
names = {'WS_TLET_P_NFC': 'open_defecation',
         'WS_TLET_P_IMP': 'improved_sanitation',
         'WS_TLET_P_BAS': 'basic_sanitation'}
df['indicator'] = df['IndicatorId'].map(names)

states = df[df['is_state']]
zones = df[~df['is_state']]

def make_table(indicator, ascending):
    """One row per state, one column per survey year, plus the 2013-2024 change."""
    t = states[states['indicator'] == indicator].pivot(index='area', columns='SurveyYear', values='Value')
    t['change_2013_2024'] = (t[2024] - t[2013]).round(1)
    return t.sort_values('change_2013_2024', ascending=ascending, kind='stable')

od_wide = make_table('open_defecation', ascending=True)
bs_wide = make_table('basic_sanitation', ascending=False)

change = pd.DataFrame({'od_change': od_wide['change_2013_2024'],
                       'bs_change': bs_wide['change_2013_2024']})

def ols(data, y='od_change', x='bs_change'):
    return sm.OLS(data[y], sm.add_constant(data[[x]])).fit(cov_type='HC3')

samples = {'All 37 areas': change,
           'Without Ebonyi and Yobe (largest changes)': change.drop(['Ebonyi', 'Yobe']),
           'Without Kebbi, Jigawa and Borno (less reliable data)': change.drop(['Kebbi', 'Jigawa', 'Borno'])}

rows = []
for name, data in samples.items():
    m = ols(data)
    low, high = m.conf_int().loc['bs_change']
    rows.append({'Sample': name, 'n': int(m.nobs), 'Slope': round(m.params['bs_change'], 2),
                 '95% CI': f'{low:.2f} to {high:.2f}', 'p-value': round(m.pvalues['bs_change'], 3),
                 'R-squared': round(m.rsquared, 2)})
results = pd.DataFrame(rows)

out = [results.to_string(index=False)]
for name, data in samples.items():
    out.append(f'===== {name} =====\n{ols(data).summary()}')
print(out[0])
(ROOT / 'report' / 'regression_summary.txt').write_text('\n\n'.join(out), encoding='utf-8')
print('Saved report/regression_summary.txt')
