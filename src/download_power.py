import os
import requests
import pandas as pd
import matplotlib.pyplot as plt

POWER_DAILY_URL = "https://power.larc.nasa.gov/api/temporal/daily/point"


def fetch_power_daily(
    latitude: float,
    longitude: float,
    start_date: str,
    end_date: str,
    parameter: str = "T2M",
    community: str = "AG",
) -> pd.DataFrame:
    """
    Fetch NASA POWER daily point data.

    start_date, end_date must be YYYYMMDD strings.
    """
    params = {
        "parameters": parameter,     # IMPORTANT: single string like "T2M"
        "community": community,
        "longitude": longitude,
        "latitude": latitude,
        "start": start_date,
        "end": end_date,
        "format": "JSON",
    }

    r = requests.get(POWER_DAILY_URL, params=params, timeout=60)
    r.raise_for_status()
    data = r.json()

    values = data["properties"]["parameter"][parameter]
    df = pd.DataFrame.from_dict(values, orient="index", columns=[parameter])
    df.index = pd.to_datetime(df.index, format="%Y%m%d")
    df.index.name = "time"

    df = df.replace(-999, pd.NA).dropna()
    return df


def save_plot(df: pd.DataFrame, outpath: str, title: str) -> None:
    os.makedirs(os.path.dirname(outpath), exist_ok=True)

    ax = df.plot(figsize=(10, 5), linewidth=1)
    ax.set_title(title)
    ax.set_xlabel("Date")
    ax.set_ylabel("Temperature (°C)")
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(outpath, dpi=200)
    plt.close()


def main():
    lat, lon = 36.1156, -97.0584  # Stillwater, OK
    start_date = "20230101"
    end_date = "20231231"

    print("Downloading NASA POWER daily T2M data...")
    df = fetch_power_daily(lat, lon, start_date, end_date, parameter="T2M")

    os.makedirs("data", exist_ok=True)
    os.makedirs("figures", exist_ok=True)

    csv_path = os.path.join("data", "nasa_power_daily_t2m_stillwater_2023.csv")
    df.to_csv(csv_path)
    print(f"Data saved to {csv_path}")
    print(df.head())

    fig_path = os.path.join("figures", "nasa_power_daily_t2m_stillwater_2023.png")
    save_plot(df, fig_path, title="NASA POWER Daily 2m Air Temperature (T2M) - Stillwater, OK (2023)")
    print(f"Plot saved to {fig_path}")


if __name__ == "__main__":
    main()
