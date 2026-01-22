import os
import argparse
import requests
import pandas as pd
import matplotlib.pyplot as plt

POWER_DAILY_URL = "https://power.larc.nasa.gov/api/temporal/daily/point"


def fetch_power_daily(latitude, longitude, start_date, end_date, parameter, community="AG"):
    params = {
        "parameters": parameter,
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


def save_plot(df, outpath, title, ylabel):
    os.makedirs(os.path.dirname(outpath), exist_ok=True)
    ax = df.plot(figsize=(10, 5), linewidth=1)
    ax.set_title(title)
    ax.set_xlabel("Date")
    ax.set_ylabel(ylabel)
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(outpath, dpi=200)
    plt.close()


def main():
    parser = argparse.ArgumentParser(description="Download NASA POWER daily point data and plot it.")
    parser.add_argument("--lat", type=float, required=True)
    parser.add_argument("--lon", type=float, required=True)
    parser.add_argument("--start", type=str, required=True, help="YYYYMMDD")
    parser.add_argument("--end", type=str, required=True, help="YYYYMMDD")
    parser.add_argument("--params", type=str, default="T2M", help="Comma-separated, e.g. T2M,PRECTOTCORR")
    parser.add_argument("--community", type=str, default="AG")
    args = parser.parse_args()

    parameters = [p.strip() for p in args.params.split(",") if p.strip()]

    os.makedirs("data", exist_ok=True)
    os.makedirs("figures", exist_ok=True)

    wide = []
    for p in parameters:
        print(f"Downloading {p}...")
        df = fetch_power_daily(args.lat, args.lon, args.start, args.end, parameter=p, community=args.community)

        csv_path = os.path.join("data", f"power_daily_{p}_{args.lat:.4f}_{args.lon:.4f}_{args.start}_{args.end}.csv")
        df.to_csv(csv_path)
        print(f"Saved: {csv_path}")

        ylabel = "Value"
        if p == "T2M":
            ylabel = "Temperature (°C)"
        if p == "PRECTOTCORR":
            ylabel = "Precipitation (mm/day)"

        fig_path = os.path.join("figures", f"{p}_{args.lat:.4f}_{args.lon:.4f}_{args.start}_{args.end}.png")
        save_plot(df, fig_path, title=f"NASA POWER Daily {p}", ylabel=ylabel)
        print(f"Saved: {fig_path}")

        wide.append(df)

    # Save a combined wide CSV too
    if len(wide) > 1:
        combined = pd.concat(wide, axis=1)
        combined_path = os.path.join("data", f"power_daily_combined_{args.lat:.4f}_{args.lon:.4f}_{args.start}_{args.end}.csv")
        combined.to_csv(combined_path)
        print(f"Saved combined: {combined_path}")


if __name__ == "__main__":
    main()



