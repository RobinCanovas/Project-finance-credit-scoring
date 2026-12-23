"""Shared data loading for every notebook of the project.

Same rules as week 1 (`01_exploration.ipynb`) and the same train/test split
for every model, so that results stay comparable from one week to the next.
"""
from pathlib import Path
import io
import urllib.request
import warnings
import zipfile

import pandas as pd
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
UCI_URL = "https://archive.ics.uci.edu/static/public/350/default+of+credit+card+clients.zip"

TEST_SIZE = 0.3
SEED = 42


def load_clean_data(raw_dir=RAW_DIR):
    """Load the UCI file and apply the week-1 cleaning.

    Downloads the file into data/raw/ on first use. Returns one row per client
    (index = ID): 23 features and the target `default` (1 = default next month).
    """
    raw_dir = Path(raw_dir)
    raw_dir.mkdir(parents=True, exist_ok=True)
    candidates = sorted(raw_dir.glob("*.xls*"))
    if not candidates:
        print("Downloading from UCI...")
        with urllib.request.urlopen(UCI_URL, timeout=60) as response:
            content = response.read()
        with zipfile.ZipFile(io.BytesIO(content)) as z:
            z.extractall(raw_dir)
        candidates = sorted(raw_dir.glob("*.xls*"))
    raw_file = candidates[0]

    # pandas 3 announces that its xlrd reader for old .xls files is deprecated:
    # it still works, so the warning is silenced to keep the output readable.
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message="The xlrd engine is deprecated")
        df = pd.read_excel(raw_file, header=1, index_col="ID")
    df = df.rename(columns={"default payment next month": "default", "PAY_0": "PAY_1"})
    # Undocumented codes merged into "others" (rules decided in week 1).
    df["EDUCATION"] = df["EDUCATION"].replace({0: 4, 5: 4, 6: 4})
    df["MARRIAGE"] = df["MARRIAGE"].replace({0: 3})
    return df


def split(df):
    """Project-wide train/test split: 70/30, stratified on the target, fixed seed."""
    X = df.drop(columns="default")
    y = df["default"]
    return train_test_split(X, y, test_size=TEST_SIZE, stratify=y, random_state=SEED)
