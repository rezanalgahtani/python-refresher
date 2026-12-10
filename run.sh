#!/bin/bash

# This one works: forest fire emissions for the United States
python print_fires.py --country "United States of America" \
    --country_column 0 --fires_column 3 \
    --file_name Agrofood_co2_emission.csv

# This one gives an error: the file does not exist
python print_fires.py --country "United States of America" \
    --country_column 0 --fires_column 3 \
    --file_name missing_file.csv

# This one gives an error: column 0 holds country names, not numbers
python print_fires.py --country "United States of America" \
    --country_column 0 --fires_column 0 \
    --file_name Agrofood_co2_emission.csv
