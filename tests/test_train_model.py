import unittest
import os
import joblib
import sys

# Add the parent directory to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from generate_data import generate_synthetic_data
from train_model import train_model

class TestTrainModel(unittest.TestCase):
    """Tests for the model training script."""

    def setUp(self):
        """Set up for the tests."""
        self.data_filename = "test_trips_for_model.csv"
        self.model_filename = "test_travel_model.joblib"
        self.num_samples = 100

        # Generate a small dataset for testing
        generate_synthetic_data(num_samples=self.num_samples, filename=self.data_filename)

    def tearDown(self):
        """Tear down after the tests."""
        if os.path.exists(self.data_filename):
            os.remove(self.data_filename)
        if os.path.exists(self.model_filename):
            os.remove(self.model_filename)

    def test_trains_model(self):
        """Tests that the script trains and saves a model."""
        train_model(filename=self.data_filename, model_output=self.model_filename)

        # Check that the model file is created
        self.assertTrue(os.path.exists(self.model_filename))

        # Check that the model can be loaded
        model = joblib.load(self.model_filename)
        self.assertIsNotNone(model)

if __name__ == '__main__':
    unittest.main()
