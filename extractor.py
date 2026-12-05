from pathlib import Path
import pandas as pd

def extract(csv_path: str):
    p = Path(csv_path)
    if not p.exists():
        raise FileNotFoundError(f"CSV not found: {csv_path}")
    return pd.read_csv(p)
