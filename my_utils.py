import sys


def get_column(file_name, query_column, query_value, result_column=1):
    """Return the values in result_column, as integers, for rows where
    query_column matches query_value. result_column defaults to 1.
    Empty values are skipped."""
    results = []

    try:
        f = open(file_name, 'r')
    except FileNotFoundError:
        print('Error: could not find the file ' + file_name)
        sys.exit(1)
    except PermissionError:
        print('Error: no permission to read ' + file_name)
        sys.exit(1)

    for line in f:
        values = line.rstrip().split(',')
        if values[query_column] == query_value:
            value = values[result_column]
            if value == '':
                continue
            try:
                results.append(int(float(value)))
            except ValueError:
                print('Error: could not convert "' + value +
                      '" to an integer')
                f.close()
                sys.exit(1)
    f.close()
    return results


def mean(values):
    """Return the mean of a list of integers."""
    if len(values) == 0:
        raise ValueError('Cannot find the mean of an empty list')
    return sum(values) / len(values)


def median(values):
    """Return the median of a list of integers."""
    if len(values) == 0:
        raise ValueError('Cannot find the median of an empty list')
    sorted_values = sorted(values)
    n = len(sorted_values)
    middle = n // 2
    if n % 2 == 1:
        return sorted_values[middle]
    return (sorted_values[middle - 1] + sorted_values[middle]) / 2


def std(values):
    """Return the population standard deviation of a list of integers."""
    if len(values) == 0:
        raise ValueError('Cannot find the standard deviation of an '
                         'empty list')
    m = mean(values)
    total = 0
    for v in values:
        total += (v - m) ** 2
    return (total / len(values)) ** 0.5
