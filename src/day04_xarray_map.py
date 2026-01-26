import os
import matplotlib.pyplot as plt
import xarray as xr

from gridded_utils import load_tutorial_air_temperature, subset_bbox, time_mean


def save_fig(path: str):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    plt.tight_layout()
    plt.savefig(path, dpi=200)
    plt.close()


def main():
    ds = load_tutorial_air_temperature()

    print("Dataset summary:")
    print(ds)

    # Variable name in this tutorial dataset
    var = "air"
    if var not in ds:
        raise ValueError(f"Expected variable '{var}'. Found: {list(ds.data_vars)}")

    # Optional: subset roughly around central US (not perfect, but enough for practice)
    # Lon in the tutorial dataset is typically 0..360, not -180..180.
    # We'll detect and adjust.
    lon = ds["lon"].values
    use_0360 = (lon.min() >= 0) and (lon.max() > 180)

    if use_0360:
        # 360 system: Oklahoma area is about 360-97 = 263
        lon_min, lon_max = 250, 285
    else:
        lon_min, lon_max = -110, -80

    lat_min, lat_max = 25, 45

    ds_sub = subset_bbox(ds, lon_min=lon_min, lon_max=lon_max, lat_min=lat_min, lat_max=lat_max)

    da = ds_sub[var]
    da_mean = time_mean(da)

    # Plot map
    plt.figure(figsize=(10, 6))
    # pcolormesh expects 2D arrays and coordinate grids handled by xarray plotting
    da_mean.plot()
    plt.title("Mean Air Temperature (xarray tutorial dataset)")
    save_fig("figures/day04_map_mean.png")

    # Save a small NetCDF output to show you can write gridded data
    os.makedirs("data", exist_ok=True)
    out_nc = "data/day04_air_mean_subset.nc"
    da_mean.to_dataset(name=f"{var}_mean").to_netcdf(out_nc)
    print(f"Saved subset mean NetCDF: {out_nc}")


if __name__ == "__main__":
    main()
