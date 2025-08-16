import numpy as np, pandas as pd

def compute_metrics(df: pd.DataFrame):
    if df is None or df.empty or 'Close' not in df.columns: return {}
    c=df['Close'].dropna();
    if len(c)<2: return {}
    return {
        'return_pct': round(float((c.iloc[-1]/c.iloc[0]-1)*100),2),
        'max_drawdown_pct': round(float((c/c.cummax()-1).min()*100),2),
        'ann_volatility_pct': round(float(c.pct_change().dropna().std()*np.sqrt(252)*100),2),
    }
