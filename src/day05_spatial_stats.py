import os
import xarray as xr
import matplotlib.pyplot as plt


def save_fig(path: str):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    plt.tight_layout()
    plt.savefig(path, dpi=200)
    plt.close()


def main():
    # Load Day 4 output
    in_nc = "data/day04_air_mean_subset.nc"
    if not os.path.exists(in_nc):
        raise FileNotFoundError("Run Day 4 first to generate the NetCDF file.")

    ds = xr.open_dataset(in_nc)

    var = list(ds.data_vars)[0]
    da = ds[var]

    print("Loaded variable:", var)
    print("Dims:", da.dims)

    # -----------------------------
    # 1) Spatial mean time series
    # -----------------------------
    # Note: our Day 4 output is already time-mean,
    # so for learning purposes we reload full dataset instead.
    ds_full = xr.tutorial.open_dataset("air_temperature")
    da_full = ds_full["air"]

    # subset same region logic as Day 4
    lon_min, lon_max = 250, 285
    lat_min, lat_max = 25, 45
    da_sub = da_full.sel(lon=slice(lon_min, lon_max), lat=slice(lat_max, lat_min))

    spatial_mean = da_sub.mean(dim=("lat", "lon"))

    plt.figure(figsize=(11, 4))
    spatial_mean.plot()
    plt.title("Spatial Mean Air Temperature (subset region)")
    plt.xlabel("Time")
    plt.ylabel("Temperature")
    save_fig("figures/day05_spatial_mean_timeseries.png")

    # -----------------------------
    # 2) Monthly climatological cycle
    # -----------------------------
    monthly_cycle = spatial_mean.groupby("time.month").mean()

    plt.figure(figsize=(7, 4))
    plt.plot(monthly_cycle["month"], monthly_cycle, marker="o")
    plt.title("Monthly Mean Air Temperature (Spatial Average)")
    plt.xlabel("Month")
    plt.ylabel("Temperature")
    plt.grid(True, alpha=0.3)
    save_fig("figures/day05_monthly_cycle.png")

    print("Monthly climatology:")
    print(monthly_cycle.values)


if __name__ == "__main__":
    main()
