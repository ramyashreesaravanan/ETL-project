from pathlib import Path
import matplotlib.pyplot as plt

def create_report(df, out_dir: str = 'reports') -> str:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    img = out / 'summary.png'
    fig, ax = plt.subplots(figsize=(6, 4))
    if 'amount' in df.columns:
        df['amount'].dropna().plot(kind='hist', ax=ax)
        ax.set_title('Amount distribution')
    else:
        df.head(10).plot(ax=ax)
        ax.set_title('Sample rows')
    fig.tight_layout()
    fig.savefig(img)
    plt.close(fig)
    html = out / 'report.html'
    stats = ''
    try:
        stats = df.describe().to_html()
    except Exception:
        stats = '<p>No stats available</p>'
    html.write_text(f"<html><body><h1>ETL Report</h1>{stats}<img src='summary.png' /></body></html>", encoding='utf-8')
    return str(html)
