import streamlit as st
import yfinance as yf

st.set_page_config(
    page_title = "Painel da B3",
    layout = "wide"
)

st.header("**PAINEL DE PREÇO E DIVIDENDOS DA B3**")

ticker = st.text_input('Digite o ticker da ação', 'PETR4')
empresa = yf.Ticker(f"{ticker}.SA")

tickerDF = empresa.history(
    start="2016-01-01",
    end="2026-06-30"
)

col1, col2, col3 = st.columns(3)

with col1:
    st.write(f"**Empresa:** {empresa.info['longName']}")
with col2:
    st.write(f"**Setor:** {empresa.info['industry']}")
with col3:
    st.write(f"**Preço Atual:** {empresa.info['currentPrice']:.2f}")

st.line_chart(tickerDF['Close'])
st.bar_chart(tickerDF['Dividends'])