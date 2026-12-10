def get_column(file_name, query_column, query_value, result_column=1):
    """Return the values in result_column for rows where
    query_column matches query_value. result_column defaults to 1."""
    results = []
    f = open(file_name, 'r')
    for line in f:
        values = line.rstrip().split(',')
        if values[query_column] == query_value:
            results.append(values[result_column])
    f.close()
    return results
