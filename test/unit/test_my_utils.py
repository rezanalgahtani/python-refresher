import os
import random
import statistics
import sys
import unittest

sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))
import my_utils  # noqa: E402

DATA_FILE = os.path.join(os.path.dirname(__file__), '..', 'data',
                         'test_data.csv')


def random_list():
    """Make a list of random integers with a random length."""
    length = random.randint(1, 100)
    return [random.randint(-1000, 1000) for i in range(length)]


class TestMean(unittest.TestCase):

    def test_mean_random(self):
        for i in range(100):
            values = random_list()
            self.assertAlmostEqual(my_utils.mean(values),
                                   statistics.mean(values))

    def test_mean_same_values(self):
        value = random.randint(-1000, 1000)
        self.assertEqual(my_utils.mean([value] * 10), value)

    def test_mean_empty(self):
        with self.assertRaises(ValueError):
            my_utils.mean([])


class TestMedian(unittest.TestCase):

    def test_median_random(self):
        for i in range(100):
            values = random_list()
            self.assertAlmostEqual(my_utils.median(values),
                                   statistics.median(values))

    def test_median_odd_and_even(self):
        self.assertEqual(my_utils.median([3, 1, 2]), 2)
        self.assertEqual(my_utils.median([4, 1, 3, 2]), 2.5)

    def test_median_empty(self):
        with self.assertRaises(ValueError):
            my_utils.median([])


class TestStd(unittest.TestCase):

    def test_std_random(self):
        for i in range(100):
            values = random_list()
            self.assertAlmostEqual(my_utils.std(values),
                                   statistics.pstdev(values))

    def test_std_same_values(self):
        value = random.randint(-1000, 1000)
        self.assertEqual(my_utils.std([value] * 10), 0)

    def test_std_empty(self):
        with self.assertRaises(ValueError):
            my_utils.std([])


class TestGetColumn(unittest.TestCase):

    def test_get_column_country(self):
        fires = my_utils.get_column(DATA_FILE, 0, 'Canada',
                                    result_column=3)
        self.assertEqual(fires, [1678, 1678, 1678])

    def test_get_column_empty_values(self):
        fires = my_utils.get_column(DATA_FILE, 0, 'Holy See',
                                    result_column=3)
        self.assertEqual(fires, [])

    def test_get_column_missing_country(self):
        fires = my_utils.get_column(DATA_FILE, 0, 'Not A Country',
                                    result_column=3)
        self.assertEqual(fires, [])

    def test_get_column_missing_file(self):
        with self.assertRaises(SystemExit):
            my_utils.get_column('no_such_file.csv', 0, 'Canada')

    def test_get_column_not_a_number(self):
        with self.assertRaises(SystemExit):
            my_utils.get_column(DATA_FILE, 0, 'Canada', result_column=0)


if __name__ == '__main__':
    unittest.main()
