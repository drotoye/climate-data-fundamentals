import xarray as xr


def load_tutorial_air_temperature() -> xr.Dataset:
    """
    Loads xarray tutorial dataset 'air_temperature'.
    Returns an xarray Dataset.
    """
    ds = xr.tutorial.open_dataset("air_temperature")
    return ds


def subset_bbox(ds: xr.Dataset, lon_min: float, lon_max: float, lat_min: float, lat_max: float) -> xr.Dataset:
    if "lon" not in ds.coords or "lat" not in ds.coords:
        raise ValueError(f"Expected coords lon/lat. Found coords: {list(ds.coords)}")

    lat_vals = ds["lat"].values
    lon_vals = ds["lon"].values

    # Ensure slices match coordinate ordering
    if lat_vals[0] > lat_vals[-1]:  # descending
        lat_slice = slice(lat_max, lat_min)
    else:  # ascending
        lat_slice = slice(lat_min, lat_max)

    if lon_vals[0] > lon_vals[-1]:  # descending
        lon_slice = slice(lon_max, lon_min)
    else:
        lon_slice = slice(lon_min, lon_max)

    return ds.sel(lon=lon_slice, lat=lat_slice)


def time_mean(da: xr.DataArray) -> xr.DataArray:
    """
    Compute mean across time dimension.
    """
    if "time" not in da.dims:
        raise ValueError(f"Expected 'time' in dims. Found dims: {da.dims}")
    return da.mean("time")
