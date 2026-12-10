import argparse
import sys
import my_utils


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
    parser.add_argument('--operation', type=str,
                        choices=['mean', 'median', 'std'],
                        help='Optional: mean, median, or std of the values')
    args = parser.parse_args()

    fires = my_utils.get_column(args.file_name, args.country_column,
                                args.country,
                                result_column=args.fires_column)

    if args.operation is None:
        print(fires)
        return

    try:
        if args.operation == 'mean':
            print(my_utils.mean(fires))
        elif args.operation == 'median':
            print(my_utils.median(fires))
        elif args.operation == 'std':
            print(my_utils.std(fires))
    except ValueError:
        print('Error: no values found for ' + args.country)
        sys.exit(1)


if __name__ == '__main__':
    main()
