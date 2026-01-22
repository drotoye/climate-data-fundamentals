# climate-data-fundamentals

Day 1 project in a 30-day Climate Python portfolio.

## What this repo does
- Downloads real daily climate data from NASA POWER API
- Saves data to CSV
- Generates a publication-style time series plot

## Dataset
NASA POWER Daily Point Data (T2M: 2m air temperature in °C)

## Run 
```bash
pip install -r requirements.txt 
python src/download_power.py    ##(Day 1)

python src/power_cli.py --lat 36.1156 --lon -97.0584 --start 20230101 --end 20231231 --params T2M,PRECTOTCORR ## CLI usage (Day 2)
