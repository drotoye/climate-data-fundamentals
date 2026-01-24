import pandas as pd


def add_rolling_means(df: pd.DataFrame, col: str, windows=(7, 30)) -> pd.DataFrame:
    """
    Add rolling mean columns to a time-indexed DataFrame.
    """
    out = df.copy()
    for w in windows:
        out[f"{col}_roll{w}"] = out[col].rolling(window=w, min_periods=w).mean()
    return out


def monthly_climatology(df: pd.DataFrame, col: str) -> pd.Series:
    """
    Compute monthly climatology (mean for each month).
    Returns a Series indexed by month (1..12).
    """
    # group by month number
    clim = df[col].groupby(df.index.month).mean()
    clim.index.name = "month"
    clim.name = f"{col}_monthly_clim"
    return clim


def add_monthly_anomaly(df: pd.DataFrame, col: str, clim: pd.Series) -> pd.DataFrame:
    """
    Add anomaly column: value minus that month’s climatology.
    """
    out = df.copy()
    month = out.index.month
    out[f"{col}_anom"] = out[col] - month.map(clim)
    return out
