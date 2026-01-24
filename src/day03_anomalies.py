import os
import pandas as pd
import matplotlib.pyplot as plt

from processing import add_rolling_means, monthly_climatology, add_monthly_anomaly


def save_fig(path: str):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    plt.tight_layout()
    plt.savefig(path, dpi=200)
    plt.close()


def main():
    # input from Day 1 output
    in_csv = "data/nasa_power_daily_t2m_stillwater_2023.csv"
    if not os.path.exists(in_csv):
        raise FileNotFoundError(
            f"Missing input file: {in_csv}. Run Day 1 script first to generate it."
        )

    df = pd.read_csv(in_csv, parse_dates=["time"], index_col="time")

    col = "T2M"
    if col not in df.columns:
        raise ValueError(f"Expected column '{col}' in {in_csv}. Found: {list(df.columns)}")

    # 1) rolling means
    df2 = add_rolling_means(df, col=col, windows=(7, 30))

    # 2) monthly climatology
    clim = monthly_climatology(df2, col=col)

    # 3) anomaly
    df3 = add_monthly_anomaly(df2, col=col, clim=clim)

    # save processed output
    os.makedirs("data", exist_ok=True)
    out_csv = "data/day03_t2m_processed_2023.csv"
    df3.to_csv(out_csv)
    print(f"Saved processed CSV: {out_csv}")

    # -------------------
    # Plot 1: Rolling means
    # -------------------
    plt.figure(figsize=(11, 5))
    plt.plot(df3.index, df3[col], linewidth=0.8, label="Daily T2M")
    plt.plot(df3.index, df3[f"{col}_roll7"], linewidth=1.2, label="7-day rolling mean")
    plt.plot(df3.index, df3[f"{col}_roll30"], linewidth=1.6, label="30-day rolling mean")
    plt.title("Daily Temperature with Rolling Means (NASA POWER T2M)")
    plt.xlabel("Date")
    plt.ylabel("Temperature (°C)")
    plt.grid(True, alpha=0.3)
    plt.legend()
    save_fig("figures/day03_t2m_rolling.png")

    # -------------------
    # Plot 2: Anomalies
    # -------------------
    plt.figure(figsize=(11, 4))
    plt.plot(df3.index, df3[f"{col}_anom"], linewidth=1.0)
    plt.axhline(0, linewidth=1)
    plt.title("Daily Temperature Anomaly (Daily minus Monthly Climatology)")
    plt.xlabel("Date")
    plt.ylabel("T2M anomaly (°C)")
    plt.grid(True, alpha=0.3)
    save_fig("figures/day03_t2m_anomaly.png")

    # print monthly climatology (for sanity)
    print("\nMonthly climatology (°C):")
    print(clim.round(2))


if __name__ == "__main__":
    main()