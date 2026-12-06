import plotly.express as px
import pandas as pd

def plot_close(close: pd.DataFrame, title="Close price", rebase=False):
    """Plot close price against date. rebase=True starts every line at 100."""
    df = close.dropna(how="all")['Close']
    
    if rebase:
        df = df/ df.apply(lambda s: s.dropna().iloc[0]) * 100

    fig = px.line(
        df,
        x=df.index,
        y=df.columns,
        labels={"x": "Date", "value":  "Price", "variable": "Ticker"},
        title=title,
    )
    fig.update_layout(hovermode="x unified", legend_title_text="")
    return fig