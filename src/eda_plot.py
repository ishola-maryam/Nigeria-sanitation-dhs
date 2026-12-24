"""Recreates the five charts of the sanitation project (Nigeria DHS 2013, 2018, 2024).

Run from anywhere:  python src/eda_plot.py
Charts are saved in the figures/ folder.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import statsmodels.api as sm

ROOT = Path(__file__).resolve().parent.parent
FIGS = ROOT / 'figures'
FIGS.mkdir(exist_ok=True)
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

def change_chart(table, good_is_negative, xlabel, title, filename):
    """Horizontal bars: green = improved, red = got worse."""
    ch = table['change_2013_2024']
    improved = ch < 0 if good_is_negative else ch > 0
    fig, ax = plt.subplots(figsize=(8, 10))
    ax.barh(ch.index, ch, color=np.where(improved, '#1a7f37', '#c62828'), height=0.7)
    for i, v in enumerate(ch):
        ax.text(v + (0.6 if v >= 0 else -0.6), i, f'{v:+.1f}' if v else '0.0', va='center',
                ha='left' if v >= 0 else 'right', fontsize=8, color='#333333')
    ax.axvline(0, color='black', linewidth=0.8)
    ax.invert_yaxis()
    ax.margins(y=0.01, x=0.1)
    ax.spines[['top', 'right']].set_visible(False)
    ax.set_xlabel(xlabel)
    ax.set_title(title + '\n(green = improved, red = got worse)', fontsize=11)
    fig.text(0.01, 0.005, 'Source: DHS Program API, Nigeria DHS 2013 and 2024', fontsize=8)
    fig.tight_layout(rect=(0, 0.015, 1, 1))
    fig.savefig(FIGS / filename, dpi=200)
    plt.close(fig)

change_chart(od_wide, True, 'Change in population practising open defecation (percentage points)',
             'Change in open defecation by state, Nigeria, 2013–2024', 'fig1_change_open_defecation.png')

change_chart(bs_wide, False, 'Change in population with basic sanitation service (percentage points)',
             'Change in basic sanitation by state, Nigeria, 2013–2024', 'fig2_change_basic_sanitation.png')

zone_table = zones[zones['indicator'] != 'improved_sanitation'].pivot(
    index='area', columns=['indicator', 'SurveyYear'], values='Value')
zone_table = zone_table[['open_defecation', 'basic_sanitation']]

fig, axes = plt.subplots(2, 3, figsize=(9, 5.6), sharex=True, sharey=True)
years = ['2013', '2018', '2024']
for ax, zone in zip(axes.flat, zone_table.index):
    od, bs = zone_table.loc[zone, 'open_defecation'], zone_table.loc[zone, 'basic_sanitation']
    ax.plot(years, bs, marker='o', color='#1f3a60', linewidth=2, label='Basic sanitation')
    ax.plot(years, od, marker='s', color='#c2571a', linewidth=2, label='Open defecation')
    for x, (a, b) in enumerate(zip(bs, od)):
        up, down = (a, b) if a >= b else (b, a)
        ax.text(x, up + 4, f'{up:.1f}', ha='center', fontsize=8, color='#333333')
        ax.text(x, down - 8, f'{down:.1f}', ha='center', fontsize=8, color='#333333')
    ax.set_title(zone, fontsize=10)
    ax.set_ylim(0, 70)
    ax.margins(x=0.15)
    ax.grid(axis='y', alpha=0.25)
    ax.spines[['top', 'right']].set_visible(False)
for ax in axes[:, 0]:
    ax.set_ylabel('% of population')
handles, labels = axes[0, 0].get_legend_handles_labels()
fig.suptitle('Open defecation and basic sanitation by zone, Nigeria DHS 2013, 2018 and 2024', fontsize=11, y=0.99)
fig.legend(handles, labels, loc='upper center', bbox_to_anchor=(0.5, 0.955), ncol=2, frameon=False, fontsize=9)
fig.text(0.01, 0.005, 'Source: DHS Program API', fontsize=8)
fig.tight_layout(rect=(0, 0.02, 1, 0.93))
fig.savefig(FIGS / 'fig3_zones_2013_2024.png', dpi=200)
plt.close(fig)

change = pd.DataFrame({'od_change': od_wide['change_2013_2024'],
                       'bs_change': bs_wide['change_2013_2024']})

def ols(data, y='od_change', x='bs_change'):
    return sm.OLS(data[y], sm.add_constant(data[[x]])).fit(cov_type='HC3')

m = ols(change)
fig, ax = plt.subplots(figsize=(8, 5.6))
ax.axhline(0, color='#999999', linewidth=0.8)
ax.axvline(0, color='#999999', linewidth=0.8)
ax.scatter(change['bs_change'], change['od_change'], color='#1f3a60', s=36, edgecolor='white', linewidth=0.8, zorder=3)
line = np.array([change['bs_change'].min(), change['bs_change'].max()])
ax.plot(line, m.params['const'] + m.params['bs_change'] * line, color='#c2571a', linewidth=2)
for s in ['Yobe', 'Ebonyi', 'Kebbi', 'Gombe', 'Adamawa', 'Borno', 'Zamfara', 'Ogun', 'Delta', 'Kogi', 'Bauchi']:
    ax.annotate(s, (change.loc[s, 'bs_change'], change.loc[s, 'od_change']), xytext=(6, -12 if s == 'Adamawa' else 5),
                textcoords='offset points', fontsize=8, color='#333333')
ax.text(0.99, 0.98, 'Worse open defecation,\nmore basic sanitation', transform=ax.transAxes, ha='right', va='top', fontsize=8, color='#666666')
ax.text(0.99, 0.02, 'Improved on both', transform=ax.transAxes, ha='right', fontsize=8, color='#666666')
ax.text(0.01, 0.98, 'Worse on both', transform=ax.transAxes, va='top', fontsize=8, color='#666666')
ax.text(0.01, 0.02, 'Less open defecation,\nless basic sanitation', transform=ax.transAxes, fontsize=8, color='#666666')
ax.set_xlabel('Change in basic sanitation, 2013–2024 (percentage points)')
ax.set_ylabel('Change in open defecation, 2013–2024 (percentage points)')
ax.set_title(f"The two measures moved together only weakly\n(slope = {m.params['bs_change']:.2f}, R² = {m.rsquared:.2f}, n = {int(m.nobs)})", fontsize=11)
ax.spines[['top', 'right']].set_visible(False)
fig.text(0.01, 0.005, 'Source: DHS Program API, Nigeria DHS 2013 and 2024', fontsize=8)
fig.tight_layout(rect=(0, 0.02, 1, 1))
fig.savefig(FIGS / 'fig4_change_scatter.png', dpi=200)
plt.close(fig)

ladder = states.pivot(index=['area', 'SurveyYear'], columns='indicator', values='Value')
ladder['limited'] = (ladder['improved_sanitation'] - ladder['basic_sanitation']).round(1)
ladder['unimproved'] = (100 - ladder['improved_sanitation'] - ladder['open_defecation']).round(1)
ladder = ladder[['basic_sanitation', 'limited', 'unimproved', 'open_defecation']]
ladder.columns.name = None
selected = ['Yobe', 'Gombe', 'Borno', 'Kebbi', 'Ebonyi', 'Zamfara', 'Katsina', 'FCT Abuja']

fig, ax = plt.subplots(figsize=(9, 6.4))
parts = [('basic_sanitation', 'Basic (private, improved)', '#1f3a60', 'white'),
         ('limited', 'Limited (improved, shared)', '#8fb3d9', '#222222'),
         ('unimproved', 'Unimproved', '#f0c48a', '#222222'),
         ('open_defecation', 'Open defecation', '#b5480f', 'white')]
ticks, tick_labels, y = [], [], 0
for state in selected:
    for year in [2013, 2024]:
        left = 0
        for col, label, color, ink in parts:
            v = ladder.loc[(state, year), col]
            ax.barh(y, v, left=left, color=color, height=0.85, edgecolor='white', linewidth=1.2,
                    label=label if y == 0 else None)
            if v >= 5:
                ax.text(left + v / 2, y, f'{v:.0f}', ha='center', va='center', fontsize=8, color=ink)
            left += v
        ticks.append(y); tick_labels.append(f'{state}  {year}')
        y += 1
    y += 0.6
ax.set_yticks(ticks); ax.set_yticklabels(tick_labels, fontsize=9)
ax.tick_params(axis='y', length=0)
ax.invert_yaxis()
ax.set_xlim(0, 100)
ax.set_xlabel('% of population')
ax.spines[['top', 'right', 'left']].set_visible(False)
fig.suptitle('In Yobe and Gombe, unimproved toilets grew most, 2013 vs 2024', fontsize=11, y=0.985)
ax.legend(loc='lower center', bbox_to_anchor=(0.45, 1.0), ncol=4, frameon=False, fontsize=8.5)
fig.text(0.01, 0.005, 'Source: calculated from DHS Program API data. Segments under 5% are not labelled.', fontsize=8)
fig.tight_layout(rect=(0, 0.02, 1, 0.985))
fig.savefig(FIGS / 'fig5_sanitation_ladder.png', dpi=200)
plt.close(fig)

print('Saved 5 charts in', FIGS)
