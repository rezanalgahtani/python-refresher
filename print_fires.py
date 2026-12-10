import argparse
from my_utils import get_column


def main():
    parser = argparse.ArgumentParser(
        description='Print the fire emissions for one country.')
    parser.add_argument('--country', type=str, required=True,
                        help='Country name, e.g. "United States of America"')
    parser.add_argument('--country_column', type=int, required=True,
                        help='Column number that holds the country name')
    parser.add_argument('--fires_column', type=int, required=True,
                        help='Column number that holds the fire emissions')
    parser.add_argument('--file_name', type=str, required=True,
                        help='Name of the data file')
    args = parser.parse_args()

    fires = get_column(args.file_name, args.country_column, args.country,
                       result_column=args.fires_column)
    print(fires)


if __name__ == '__main__':
    main()
