from pathlib import Path
from sqlalchemy import create_engine

def load(df, table_name: str = 'data', db_path: str = 'data/etl.db'):
    p = Path(db_path)
    p.parent.mkdir(parents=True, exist_ok=True)
    engine = create_engine(f"sqlite:///{p}")
    df.to_sql(table_name, engine, if_exists='replace', index=False)
