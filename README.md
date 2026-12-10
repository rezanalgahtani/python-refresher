# python-refresher

Prints the forest fire CO2 emissions for one country from the
agricultural CO2 emission data.

## Changes
- `get_column()` in `my_utils.py` now reads the file line by line and
  returns the values in `result_column` for every row where
  `query_column` equals `query_value`. `result_column` is a named
  argument that defaults to 1.
- `print_fires.py` uses `get_column()` to print the forest fire
  emissions for the United States of America.
- `run.sh` runs `print_fires.py`.

## Usage
Put `Agrofood_co2_emission.csv` in this folder (it is not committed), then run:

    bash run.sh

## AI use
Parts of this assignment were written with help from Claude (Anthropic), 2026.
