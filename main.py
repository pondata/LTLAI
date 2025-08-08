import json
import argparse
from models import Location, Package, Truck
from solver import VrpSolver

def main():
    """The main entry point for the LTL Transportation AI Agent."""
    parser = argparse.ArgumentParser(description="LTL Transportation AI Agent")
    parser.add_argument("--input-file", type=str, default="data.json",
                        help="Path to the input JSON file.")
    args = parser.parse_args()

    # Load data from the input file.
    with open(args.input_file, 'r') as f:
        data = json.load(f)

    # Create model objects from the data.
    depot_location = Location(data["depot"]["x"], data["depot"]["y"])
    packages = [
        Package(p["id"], Location(p["x"], p["y"]), p["weight"])
        for p in data["packages"]
    ]
    trucks = [
        Truck(t["id"], t["capacity"])
        for t in data["trucks"]
    ]

    # Create and run the solver.
    solver = VrpSolver(packages, trucks, depot_location)
    solution = solver.solve()

    # Print the solution.
    if solution:
        print("LTL Transportation AI Agent Solution:")
        print(f"Total distance: {solution['total_distance']:.2f}")
        for truck_id, route_info in solution["routes"].items():
            print(f"  Truck {truck_id}:")
            print(f"    Route: {' -> '.join(route_info['packages'])}")
            print(f"    Distance: {route_info['distance']:.2f}")
            print(f"    Load: {route_info['load']}")
    else:
        print("No solution found.")

if __name__ == "__main__":
    main()
