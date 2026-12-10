#!/bin/bash
# Functional tests for print_fires.py. Run from the top of the repo:
#     bash test/func/test_print_fires.sh

test -e ssshtest || wget -q https://raw.githubusercontent.com/ryanlayer/ssshtest/master/ssshtest
. ssshtest

DATA=test/data/test_data.csv

run test_list python print_fires.py --country "United States of America" \
    --country_column 0 --fires_column 3 --file_name $DATA
assert_exit_code 0
assert_in_stdout "[1999, 1999, 1999, 1999, 1999, 1999, 3286, 1553, 3099, 3578]"

run test_mean python print_fires.py --country "United States of America" \
    --country_column 0 --fires_column 3 --file_name $DATA --operation mean
assert_exit_code 0
assert_stdout
assert_in_stdout "2351.0"

run test_median python print_fires.py --country "United States of America" \
    --country_column 0 --fires_column 3 --file_name $DATA --operation median
assert_exit_code 0
assert_in_stdout "1999.0"

run test_std python print_fires.py --country "United States of America" \
    --country_column 0 --fires_column 3 --file_name $DATA --operation std
assert_exit_code 0
assert_in_stdout "657.22"

run test_odd_median python print_fires.py --country "Canada" \
    --country_column 0 --fires_column 3 --file_name $DATA --operation median
assert_exit_code 0
assert_in_stdout "1678"

run test_missing_file python print_fires.py --country "Canada" \
    --country_column 0 --fires_column 3 --file_name no_such_file.csv
assert_exit_code 1
assert_in_stdout "could not find the file"

run test_not_a_number python print_fires.py --country "Canada" \
    --country_column 0 --fires_column 0 --file_name $DATA
assert_exit_code 1
assert_in_stdout "could not convert"

run test_no_values python print_fires.py --country "Holy See" \
    --country_column 0 --fires_column 3 --file_name $DATA --operation mean
assert_exit_code 1
assert_in_stdout "no values found"

run test_bad_operation python print_fires.py --country "Canada" \
    --country_column 0 --fires_column 3 --file_name $DATA --operation sum
assert_exit_code 2

run test_missing_arguments python print_fires.py
assert_exit_code 2
