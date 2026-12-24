"""Download the raw sanitation data from the DHS Program API.

Run from anywhere:  python src/download_data.py
Saves data/dhs_sanitation_raw.csv. This is optional: the file is already in the
repository, so the notebook also works without an internet connection.
"""
from pathlib import Path
import pandas as pd
import requests

ROOT = Path(__file__).resolve().parent.parent
url = "https://api.dhsprogram.com/rest/dhs/data"
settings = {
    "countryIds": "NG",
    "surveyIds": "NG2013DHS,NG2018DHS,NG2024DHS",
    "indicatorIds": "WS_TLET_P_NFC,WS_TLET_P_IMP,WS_TLET_P_BAS",
    "breakdown": "subnational",
    "perpage": 1000,
    "f": "json",
}
response = requests.get(url, params=settings, timeout=60)
response.raise_for_status()
raw = pd.DataFrame(response.json()["Data"])

# Expected: 3 indicators x 3 surveys x 43 areas (37 states/FCT + 6 zones) = 387 rows
if len(raw) != 387:
    raise SystemExit(f"Expected 387 rows but got {len(raw)}. The old file was not changed.")
raw.to_csv(ROOT / "data" / "dhs_sanitation_raw.csv", index=False)
print("Saved data/dhs_sanitation_raw.csv", raw.shape)
