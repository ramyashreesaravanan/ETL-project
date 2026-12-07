import pandas as pd

def transform(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df.columns = [
        c.strip().lower().replace(' ', '_')
        for c in df.columns
    ]

    if 'date' in df.columns:
        df['date'] = pd.to_datetime(
            df['date'], errors='coerce'
        )

    if 'amount' in df.columns:
        df['amount'] = pd.to_numeric(
            df['amount'], errors='coerce'
        )
        df['amount_usd'] = df['amount']

    return df
