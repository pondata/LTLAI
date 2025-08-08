import unittest
import sys
import os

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

    def test_solver_finds_solution(self):
        """Tests that the solver finds a valid solution."""
        solver = VrpSolver(self.packages, self.trucks, self.depot)
        solution = solver.solve()
        self.assertIsNotNone(solution)
        self.assertIn("routes", solution)

    def test_capacity_constraint(self):
        """Tests that the truck capacity constraint is respected."""
        solver = VrpSolver(self.packages, self.trucks, self.depot)
        solution = solver.solve()
        for truck_id, route_info in solution["routes"].items():
            truck = next(t for t in self.trucks if t.id == truck_id)
            self.assertLessEqual(route_info["load"], truck.capacity)

    def test_all_packages_delivered(self):
        """Tests that all packages are included in the routes."""
        solver = VrpSolver(self.packages, self.trucks, self.depot)
        solution = solver.solve()
        delivered_packages = set()
        for route_info in solution["routes"].values():
            for package_id in route_info["packages"]:
                delivered_packages.add(package_id)

        self.assertEqual(len(delivered_packages), len(self.packages))
        self.assertEqual(delivered_packages, {p.id for p in self.packages})

if __name__ == '__main__':
    unittest.main()
