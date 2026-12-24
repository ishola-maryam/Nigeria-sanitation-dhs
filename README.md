# Household Sanitation and Open Defecation across Nigerian States, 2013–2024

**Author:** Ishola Maryam Tinuola, Population and Development, HSE University
**Course:** Python for Population and Development (Vladislav Sergeev), 2026
**Type:** Research report with reproducible Python analysis (December 2026)

---

## Overview

About one in five Nigerians still practises open defecation, but the national figure hides large differences between states. This project follows **open defecation** and **basic sanitation** in Nigeria's 36 states and the FCT across three Demographic and Health Surveys (DHS). It also checks whether falling open defecation really came with better toilets.

## Research questions

1. How did open defecation and basic sanitation change in each state between 2013 and 2024?
2. Did the two measures move together?
3. Where open defecation fell but basic sanitation did not rise, what kind of toilet did people move to?

## Data

All data come from the [DHS Program API](https://api.dhsprogram.com), the same source used by DHS STATcompiler.

- **Surveys:** Nigeria DHS 2013, 2018 and 2024
- **Level:** 36 states and the FCT (37 areas), plus the six geopolitical zones

| Indicator | Code | Meaning |
|---|---|---|
| Open defecation (%) | `WS_TLET_P_NFC` | No toilet; uses bush, field or open space |
| Basic sanitation service (%) | `WS_TLET_P_BAS` | Improved toilet not shared with other households |
| Improved sanitation facility (%) | `WS_TLET_P_IMP` | Improved toilet, shared or not |

Each file is described in [`data/SOURCES.md`](data/SOURCES.md).

## Repository structure

```
├── data/        Raw DHS download and the tables made from it (CSV)
├── notebooks/   Sanitation_analysis.ipynb: the full analysis
├── figures/     Seven charts produced by the notebooks
├── report/      The report (Word and PDF) and the regression output
├── src/         download_data.py (gets the data from the API); eda_plot.py (recreates the charts);
│                regression_model.py (runs the regressions)
├── Python-quantitative-analysis.ipynb   Statistical tests, multiple regression and 2030 projection
├── requirements.txt
├── CITATION.cff
└── LICENSE
```

## Method

1. **Cleaning and checks.** Separated states from zones and confirmed 333 state values (37 areas × 3 indicators × 3 surveys) with nothing missing.
2. **Change by state.** 2024 value minus 2013 value, in percentage points (pp).
3. **Comparison by zone.** Trends in the six geopolitical zones.
4. **Regression.** Simple OLS of change in open defecation on change in basic sanitation (n = 37), with robust (HC3) standard errors. Repeated without unusual or less reliable states.
5. **Sanitation ladder.** Split the population into basic, limited (shared), unimproved and open defecation, to see which group grew when open defecation fell.
6. **Quantitative tests.** Paired t-tests and Wilcoxon tests (Holm-adjusted), Kruskal-Wallis tests across zones, spread between states, multiple regression, approximate tests for each state and a linear projection to 2030.

## Key results

### Change by state, 2013 to 2024

| Measure | Improved | Worse | No change | Median 2013 | Median 2018 | Median 2024 |
|---|---|---|---|---|---|---|
| Open defecation | 31 | 5 | 1 (Taraba) | 28.8% | 22.8% | 18.8% |
| Basic sanitation | 31 | 6 | 0 | 26.6% | 28.0% | 45.4% |

![Change in open defecation by state](figures/fig1_change_open_defecation.png)

![Change in basic sanitation by state](figures/fig2_change_basic_sanitation.png)

### Zones

![Open defecation and basic sanitation by zone](figures/fig3_zones_2013_2024.png)

### Did the two measures move together?

| Sample | n | Slope | 95% CI | p-value | R² |
|---|---|---|---|---|---|
| All 37 areas | 37 | −0.28 | −0.50 to −0.06 | 0.013 | 0.15 |
| Without Ebonyi and Yobe (largest changes) | 35 | −0.28 | −0.45 to −0.11 | 0.001 | 0.27 |
| Without Kebbi, Jigawa and Borno (less reliable data) | 34 | −0.27 | −0.58 to 0.03 | 0.074 | 0.12 |

A 10-point rise in basic sanitation goes with only about a 3-point fall in open defecation. The link is weak, and it is no longer significant at the 5% level when the three less reliable states are removed.

![Change in open defecation against change in basic sanitation](figures/fig4_change_scatter.png)

### Where did people move to?

![Sanitation ladder in selected states](figures/fig5_sanitation_ladder.png)

### Quantitative analysis

Full results are in [`Python-quantitative-analysis.ipynb`](Python-quantitative-analysis.ipynb).

**Average change per state, 2013 to 2024 (paired tests, n = 37)**

| Measure | Mean change (pp) | 95% CI | Cohen's d | p (t-test, Holm) | p (Wilcoxon, Holm) |
|---|---|---|---|---|---|
| Open defecation | −9.4 | −13.4 to −5.4 | −0.78 | < 0.001 | < 0.001 |
| Basic sanitation | +14.4 | +8.9 to +19.9 | 0.87 | < 0.001 | < 0.001 |

- **The gap between states did not close.** The standard deviation of open defecation stayed about the same (18.4 to 18.9) and the range grew from 60.3 to 72.9 points.
- **The weak link holds in multiple regression.** The basic sanitation coefficient stays at about −0.3 after adding the 2013 level and region (R² = 0.25).
- **Ebonyi is the only state with a clear rise.** Falls are clear in 16 states. This assumes a design effect of 20; the number of clear falls is 20 with a design effect of 10, and 12 with 30.
- **Nigeria is not on track for 2030.** At the 2013–2024 pace, about 15% would still practise open defecation in 2030. Reaching 0% needs progress about four times faster.

![Change in open defecation with approximate 95% intervals](figures/fig6_state_change_intervals.png)

![Projection to 2030](figures/fig7_2030_projection.png)

### Main findings

- **Most states improved.** 27 of 37 areas improved on both measures.
- **Progress was uneven.** Yobe cut open defecation by 43.9 pp (55.4% to 11.5%). In Ebonyi it rose by 27.3 pp to 74.8%, the highest in the country.
- **Less open defecation did not always mean better toilets.** In Yobe, the unimproved group grew by 43.1 pp (2.9% to 46.0%), while basic sanitation rose by only 1.7 pp.
- **Some states went backwards on basic sanitation.** The largest falls were in Kebbi (−19.9 pp), Gombe (−19.1 pp) and Adamawa (−13.3 pp).
- **The highest rates in 2024** were in Ebonyi (74.8%), Kogi (68.8%), Plateau (60.1%) and Niger (51.0%).

**Policy implication:** progress should be judged on basic sanitation as well as on open defecation. Ebonyi, Kogi, Plateau and Niger need the most help to end open defecation. States like Yobe and Gombe need help moving from unimproved to basic toilets.

## How to run the analysis

These steps are for Windows.

1. **Install Python 3** from [python.org](https://www.python.org).
2. **Get the project.** On the GitHub page, click **Code → Download ZIP**, then extract it.
3. **Open Command Prompt in the project folder.** Open the folder in File Explorer, click the address bar, type `cmd` and press **Enter**.
4. **Install the packages:**
   ```
   py -m pip install -r requirements.txt
   ```
5. **Start Jupyter:**
   ```
   py -m jupyterlab
   ```
6. **Run the notebook.** Open `notebooks/Sanitation_analysis.ipynb` and choose **Kernel → Restart Kernel and Run All Cells**.
7. **Run the quantitative analysis.** Open `Python-quantitative-analysis.ipynb` in the main folder and do the same.

The raw data file is included, so no internet connection is needed for steps 6 and 7.

### Optional: run the scripts without Jupyter

```
py src/download_data.py
py src/eda_plot.py
py src/regression_model.py
```

The first downloads the raw data again from the DHS API (internet needed). The second saves figures 1 to 5 to `figures/`. The third saves the regression output to `report/regression_summary.txt`.

### Common problems

| Error | Fix |
|---|---|
| `ModuleNotFoundError: No module named '...'` | Run step 4 again, then restart the kernel |
| `NameError: name '...' is not defined` | Cells were run out of order. Use **Restart Kernel and Run All Cells** |
| `FileNotFoundError: '../data/...'` | Keep `Sanitation_analysis.ipynb` in `notebooks/` and `Python-quantitative-analysis.ipynb` in the main folder |
| `'jupyter' is not recognized` | Start it with `py -m jupyterlab` |

## Limitations

- These are survey estimates, and the API download has no confidence intervals. The tests for single states use an assumed design effect, so they are approximate.
- Some states jump sharply between surveys. Kebbi's basic sanitation was 55.0%, 9.2% and 35.1%, which probably reflects the samples more than real change.
- Insecurity limited the 2018 survey in Borno, so its figures are less reliable.
- The unimproved group is a remainder (100 − improved − open defecation) and may include a few "other" answers. It also depends on the improved indicator being comparable between 2013 and 2024, which the report treats with caution.
- The regression uses 37 state averages. It shows a pattern, not cause and effect, and says nothing about individual households (ecological fallacy).

## Main data sources

- The DHS Program. (2026). *DHS Program Indicator Data API.* https://api.dhsprogram.com
- Federal Ministry of Health and Social Welfare, National Population Commission & ICF. (2025). *Nigeria Demographic and Health Survey 2024.*
- National Population Commission & ICF. (2019). *Nigeria Demographic and Health Survey 2018.*
- National Population Commission & ICF International. (2014). *Nigeria Demographic and Health Survey 2013.*

The full reference list is in the report in `report/`.

## Citation

Ishola, M. T. (2026). *Household sanitation and open defecation across Nigerian states, 2013–2024* [Research report and Python analysis]. HSE University.

## Use of AI

Claude, an AI assistant by Anthropic, was used to write and debug the Python code, to add the zone, regression, sanitation ladder and quantitative analysis, and to draft this README and the explanatory notes in the notebooks. The layout follows a [project by Okoro Emmanuel Chijioke](https://github.com/EmmanuelChijiokeOkoro/Addressing-maternal-health-and-fertility-disparities-python-analysis).

The report in `report/` was written by the author without AI help.
