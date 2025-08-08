import unittest
import math
import sys
import os

# Add the parent directory to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from models import Location

class TestModels(unittest.TestCase):
    """Tests for the data models."""

    def test_location_distance(self):
        """Tests the distance calculation between two locations."""
        loc1 = Location(0, 0)
        loc2 = Location(3, 4)
        self.assertAlmostEqual(loc1.distance_to(loc2), 5.0)

    def test_location_distance_negative_coords(self):
        """Tests the distance calculation with negative coordinates."""
        loc1 = Location(-1, -1)
        loc2 = Location(-4, -5)
        self.assertAlmostEqual(loc1.distance_to(loc2), 5.0)

if __name__ == '__main__':
    unittest.main()
