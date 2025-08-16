import streamlit as st, plotly.express as px
from core.data_source import fetch_prices
from core.indicators import compute_metrics
from core.report import markdown_summary
st.title('ETF Analytics — Streamlit MVP')
code=st.sidebar.text_input('ETF','SPY').upper()
period=st.sidebar.selectbox('区间',['6mo','1y','2y','5y'],1)
if st.sidebar.button('运行'):
    df=fetch_prices(code, period)
    if df.empty: st.warning('无数据')
    else:
        m=compute_metrics(df)
        st.write(markdown_summary(code,m))
        df['MA20']=df['Close'].rolling(20).mean(); df['MA60']=df['Close'].rolling(60).mean()
        st.plotly_chart(px.line(df, x=df.index, y=['Close','MA20','MA60']))
