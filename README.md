# climate-data-fundamentals

Day 1 project in a 30-day Climate Python portfolio.

## What this repo does
- Downloads real daily climate data from NASA POWER API
- Saves data to CSV
- Generates a publication-style time series plot

## Dataset
NASA POWER Daily Point Data (T2M: 2m air temperature in °C)

## CLI usage (Day 2)
- Repeat the same analysis in day 1 but we us command line to input the data

## Day 3: Rolling means + monthly climatology + anomalies
This day adds basic climate processing:
- 7-day and 30-day rolling means
- monthly climatology
- daily anomaly computed as (daily value - monthly climatology)

Note: using 2023 only, the monthly climatology here is a single-year baseline for demonstration.

## Day 4: Gridded NetCDF with xarray + first map
- Loaded a gridded dataset using xarray tutorial data
- Subset by bounding box
- Computed time mean
- Saved a NetCDF output and a map figure


## Run 
```bash
pip install -r requirements.txt 
python src/download_power.py    ##(Day 1)

python src/power_cli.py --lat 36.1156 --lon -97.0584 --start 20230101 --end 20231231 --params T2M,PRECTOTCORR ## CLI usage (Day 2)

python src/day03_anomalies.py ## Day 3 Rolling means

python src/day04_xarray_map.py ## Day 4 xarray


