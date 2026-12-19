# Household Sanitation and Open Defecation across Nigerian States, 2013–2024

**Author:** Ishola Maryam Tinuola
**Course:** Python for Population and Development, HSE University (Vladislav Sergeev), 2026

## About the project
This project looks at how open defecation and basic sanitation changed across
Nigeria's 36 states and the FCT between 2013 and 2024. The full article is in `paper.pdf`.

## Data
All data comes from the DHS Program API (https://api.dhsprogram.com), the same source
used by DHS STATcompiler. The notebook downloads it directly, so anyone can check it.

- Surveys: Nigeria DHS 2013, 2018 and 2024
- Level: states (36 states + FCT)
- Indicators:
  - `WS_TLET_P_NFC`: population practising open defecation (%)
  - `WS_TLET_P_BAS`: population with basic sanitation service (%)
  - `WS_TLET_P_IMP`: population with an improved sanitation facility (%)

## Files
| File | What it is |
|---|---|
| `sanitation_analysis.ipynb` | All the Python code: download, cleaning, tables and charts |
| `dhs_sanitation_raw.csv` | The original data as downloaded from the DHS API |
| `open_defecation_by_state.csv` | Open defecation by state, 2013/2018/2024, with change |
| `basic_sanitation_by_state.csv` | Basic sanitation by state, 2013/2018/2024, with change |
| `fig1_change_open_defecation.png` | Figure 1: change in open defecation by state |
| `fig2_change_basic_sanitation.png` | Figure 2: change in basic sanitation by state |
| `paper.pdf` | The article |

## How to run the code
1. Install Python 3 from python.org
2. Install the packages:
   `py -m pip install notebook pandas matplotlib seaborn requests`
3. Start Jupyter: `py -m notebook`
4. Open `sanitation_analysis.ipynb` and choose Kernel → Restart Kernel and Run All Cells.
   An internet connection is needed because the data is downloaded from the DHS API.

## Use of AI
I used Claude (an AI assistant by Anthropic) to help me write and understand the
Python code in this project. I checked the code, ran it myself and understand what
each part does. The article (`paper.pdf`) was written by me without AI help.
