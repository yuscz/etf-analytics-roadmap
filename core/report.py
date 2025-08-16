def markdown_summary(t,m):
    g=lambda k: 'N/A' if m.get(k) is None else str(m[k])
    return f"**{t}** 收益 {g('return_pct')}% / 回撤 {g('max_drawdown_pct')}% / 波动 {g('ann_volatility_pct')}%"
