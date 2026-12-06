import streamlit as st
import pandas as pd
import json
import plotly.express as px 
import yfinance as yf
from functions import plot_close

def load_holdings():
    data = json.loads(st.secrets["holdings_json"])
    return pd.DataFrame(data["positions"])
load = load_holdings()

st.set_page_config(page_title="Portfolio Overview", layout='wide')
st.title("Portfolio Overview")

@st.cache_data(ttl=86400)
def load_prices(tickers,start):
    return yf.download(tickers,start, auto_adjust=True)[['Close','Volume']]

df = load_prices(list(load['ticker']), "2023-01-03")

st.plotly_chart(plot_close(close=df,rebase=True))