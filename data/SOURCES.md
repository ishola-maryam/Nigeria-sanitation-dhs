# Data sources

| File | Source |
|---|---|
| `dhs_sanitation_raw.csv` | DHS Program API (https://api.dhsprogram.com), Nigeria DHS 2013, 2018 and 2024. 387 rows: 3 indicators x 3 surveys x 43 areas (36 states, FCT and 6 zones). Unchanged download. |
| `open_defecation_by_state.csv`, `basic_sanitation_by_state.csv` | Made by the notebook from the raw file: one row per state, with the 2013-2024 change in percentage points. |
| `sanitation_by_zone.csv` | Made by the notebook: open defecation and basic sanitation in the six geopolitical zones. |
| `sanitation_ladder_by_state.csv` | Made by the notebook: basic, limited, unimproved and open defecation. Limited = improved - basic. Unimproved = 100 - improved - open defecation. |
| `state_summary_stats.csv`, `state_correlation.csv` | Made by the notebook. Descriptive only; each state counts once. |
| `quant_*.csv` | Made by `Python-quantitative-analysis.ipynb`: descriptive statistics, paired tests, zone tests, regression and approximate state tests. |

**Indicators:** `WS_TLET_P_NFC` (open defecation), `WS_TLET_P_BAS` (basic sanitation service), `WS_TLET_P_IMP` (improved sanitation facility). All are percentages of the de jure population.
