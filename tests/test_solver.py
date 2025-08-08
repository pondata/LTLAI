import unittest
from unittest.mock import patch, MagicMock
import sys
import os
import numpy as np

# Add the parent directory to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from models import Location, Package, Truck
from solver import VrpSolver

class TestSolver(unittest.TestCase):
    """Tests for the VRP solver."""

    def setUp(self):
        """Sets up a simple VRP problem for testing."""
        self.depot = Location(0, 0)
        self.packages = [
            Package("p1", Location(1, 1), 10),
            Package("p2", Location(2, 2), 20),
        ]
        self.trucks = [
            Truck("t1", 25),
            Truck("t2", 25),
        ]
        self.time_of_day = 12

    @patch('joblib.load')
    def test_solver_finds_solution(self, mock_joblib_load):
        """Tests that the solver finds a valid solution with a mock model."""
        # Create a mock model that returns a fixed travel time
        mock_model = MagicMock()
        mock_model.predict.return_value = np.array([100]) # Fixed travel time
        mock_joblib_load.return_value = mock_model

        solver = VrpSolver(self.packages, self.trucks, self.depot, self.time_of_day)
        solution = solver.solve()

        self.assertIsNotNone(solution)
        self.assertIn("routes", solution)
        self.assertIn("total_travel_time", solution)

    @patch('joblib.load')
    def test_capacity_constraint(self, mock_joblib_load):
        """Tests that the truck capacity constraint is respected."""
        mock_model = MagicMock()
        mock_model.predict.return_value = np.array([100])
        mock_joblib_load.return_value = mock_model

        solver = VrpSolver(self.packages, self.trucks, self.depot, self.time_of_day)
        solution = solver.solve()

        for truck_id, route_info in solution["routes"].items():
            truck = next(t for t in self.trucks if t.id == truck_id)
            self.assertLessEqual(route_info["load"], truck.capacity)

    @patch('joblib.load')
    def test_all_packages_delivered(self, mock_joblib_load):
        """Tests that all packages are included in the routes."""
        mock_model = MagicMock()
        mock_model.predict.return_value = np.array([100])
        mock_joblib_load.return_value = mock_model

        solver = VrpSolver(self.packages, self.trucks, self.depot, self.time_of_day)
        solution = solver.solve()

        delivered_packages = set()
        for route_info in solution["routes"].values():
            for package_id in route_info["packages"]:
                delivered_packages.add(package_id)

        self.assertEqual(len(delivered_packages), len(self.packages))
        self.assertEqual(delivered_packages, {p.id for p in self.packages})

if __name__ == '__main__':
    unittest.main()
