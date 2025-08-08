import unittest
import os
import pandas as pd
import sys

# Add the parent directory to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from generate_data import generate_synthetic_data

class TestGenerateData(unittest.TestCase):
    """Tests for the data generation script."""

    def setUp(self):
        """Set up for the tests."""
        self.filename = "test_trips.csv"
        self.num_samples = 100

    def tearDown(self):
        """Tear down after the tests."""
        if os.path.exists(self.filename):
            os.remove(self.filename)

    def test_generates_file(self):
        """Tests that the script generates a file."""
        generate_synthetic_data(num_samples=self.num_samples, filename=self.filename)
        self.assertTrue(os.path.exists(self.filename))

    def test_file_content(self):
        """Tests the content of the generated file."""
        generate_synthetic_data(num_samples=self.num_samples, filename=self.filename)
        data = pd.read_csv(self.filename)

        # Check headers
        expected_headers = [
            "start_x", "start_y", "end_x", "end_y",
            "time_of_day", "travel_time"
        ]
        self.assertListEqual(list(data.columns), expected_headers)

        # Check number of rows
        self.assertEqual(len(data), self.num_samples)

if __name__ == '__main__':
    unittest.main()
