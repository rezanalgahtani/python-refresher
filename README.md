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

Add `--operation mean`, `--operation median`, or `--operation std` to
print one number instead of the list. Without `--operation`, the list is
printed as before.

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
- `my_utils.py` also has `mean()`, `median()`, and `std()` (population
  standard deviation). Each raises a `ValueError` for an empty list.
- `print_fires.py` reads the command-line arguments with `argparse`
  and prints the result of `get_column()`, or the mean, median, or
  standard deviation if `--operation` is given. If there are no values
  to use, it prints an error and exits with code 1.

## Testing
Unit tests for `my_utils.py` are in `test/unit/` and use random numbers
plus fixed positive and negative cases. Run them from the top of the repo:

    python test/unit/test_my_utils.py

Functional tests for `print_fires.py` are in `test/func/` and use the
Stupid Simple Bash Testing framework (ssshtest, downloaded by the script).
They check the output, the exit codes, and each operation:

    bash test/func/test_print_fires.sh

Both use `test/data/test_data.csv`, a small file of real rows copied from
`Agrofood_co2_emission.csv` (United States 1990-1999, Holy See 1990-1991
with empty fire values, and Canada 1990-1992).

## Continuous integration
GitHub Actions runs the checks in `.github/workflows/tests.yml`
automatically when any branch is pushed and when a pull request is made
on `master`. It runs the style checks (`pycodestyle`), the unit tests,
and the functional tests. Results are on the repo's **Actions** tab.

## Style
The code follows PEP 8. Check it with:

    pycodestyle *.py test/unit/*.py

## AI use
Parts of this assignment were written with help from Claude (Anthropic), 2026.
