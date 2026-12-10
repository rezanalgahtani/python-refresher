# python-refresher

Prints the forest fire CO2 emissions for one country from the
agricultural CO2 emission data (`Agrofood_co2_emission.csv`).

## Setup
Create the environment from `environment.yml` and activate it:

    mamba env create -f environment.yml
    mamba activate swe4s

Download `Agrofood_co2_emission.csv` from the class Google Drive
(Assignments > Data) and put it in this folder. The data file is not
committed to the repo.

## Usage

    python print_fires.py --country COUNTRY --country_column N \
        --fires_column N --file_name FILE

| Argument | Meaning |
|---|---|
| `--country` | Country name, as written in the data file |
| `--country_column` | Column number of the country name (0 in this file) |
| `--fires_column` | Column number of the fire emissions (3 is Forest fires) |
| `--file_name` | Path to the data file |

Example:

    python print_fires.py --country "United States of America" \
        --country_column 0 --fires_column 3 \
        --file_name Agrofood_co2_emission.csv

This prints a list of integers, one per year from 1990 to 2020.

`run.sh` has three examples: one that works and two that give errors
(a missing file, and a column that does not hold numbers).

    bash run.sh

## How it works
- `my_utils.py` has `get_column()`. It reads the file line by line and
  returns the values in `result_column` for every row where
  `query_column` equals `query_value`. Values are returned as
  integers (decimals are cut off). Empty values are skipped.
- If the file cannot be opened, or a value cannot be turned into an
  integer, `get_column()` prints an error and exits with code 1.
- `print_fires.py` reads the command-line arguments with `argparse`
  and prints the result of `get_column()`.

## Style
The code follows PEP 8. Check it with:

    pycodestyle *.py

## AI use
Parts of this assignment were written with help from Claude (Anthropic), 2026.
