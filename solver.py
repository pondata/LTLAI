from ortools.constraint_solver import routing_enums_pb2
from ortools.constraint_solver import routing_enums_pb2
from ortools.constraint_solver import pywrapcp
from models import Location
import joblib
import numpy as np
import pandas as pd

class VrpSolver:
    """A class to solve the Vehicle Routing Problem."""

    def __init__(self, packages, trucks, depot_location, time_of_day, model_path="travel_model.joblib"):
        self.packages = packages
        self.trucks = trucks
        self.depot_location = depot_location
        self.locations = [depot_location] + [p.location for p in self.packages]
        self.num_locations = len(self.locations)
        self.num_vehicles = len(self.trucks)
        self.depot_index = 0
        self.time_of_day = time_of_day

        # Load the trained model
        self.model = joblib.load(model_path)

    def solve(self):
        """Solves the VRP and returns the solution."""
        manager = pywrapcp.RoutingIndexManager(self.num_locations, self.num_vehicles, self.depot_index)
        routing = pywrapcp.RoutingModel(manager)

        # Create the travel time callback.
        def travel_time_callback(from_index, to_index):
            from_node = manager.IndexToNode(from_index)
            to_node = manager.IndexToNode(to_index)

            from_loc = self.locations[from_node]
            to_loc = self.locations[to_node]

            # Prepare data for prediction
            feature_names = ["start_x", "start_y", "end_x", "end_y", "time_of_day"]
            features = pd.DataFrame(
                [[from_loc.x, from_loc.y, to_loc.x, to_loc.y, self.time_of_day]],
                columns=feature_names
            )

            # Predict travel time
            predicted_time = self.model.predict(features)[0]

            # ortools requires integer costs
            return int(predicted_time)

        transit_callback_index = routing.RegisterTransitCallback(travel_time_callback)
        routing.SetArcCostEvaluatorOfAllVehicles(transit_callback_index)

        # Add capacity constraint.
        def demand_callback(from_index):
            from_node = manager.IndexToNode(from_index)
            if from_node == self.depot_index:
                return 0
            return self.packages[from_node - 1].weight

        demand_callback_index = routing.RegisterUnaryTransitCallback(demand_callback)
        routing.AddDimensionWithVehicleCapacity(
            demand_callback_index,
            0,  # null capacity slack
            [truck.capacity for truck in self.trucks],  # vehicle capacities
            True,  # start cumul to zero
            "Capacity"
        )

        # Setting first solution heuristic.
        search_parameters = pywrapcp.DefaultRoutingSearchParameters()
        search_parameters.first_solution_strategy = (
            routing_enums_pb2.FirstSolutionStrategy.PATH_CHEAPEST_ARC)

        # Solve the problem.
        solution = routing.SolveWithParameters(search_parameters)

        if solution:
            return self._format_solution(manager, routing, solution)
        else:
            return None

    def _format_solution(self, manager, routing, solution):
        """Formats the solution into a dictionary."""
        output = {"routes": {}}
        total_travel_time = 0
        for vehicle_id in range(self.num_vehicles):
            index = routing.Start(vehicle_id)
            route = []
            route_travel_time = 0
            route_load = 0
            while not routing.IsEnd(index):
                node_index = manager.IndexToNode(index)
                if node_index != self.depot_index:
                    package = self.packages[node_index - 1]
                    route.append(package.id)
                    route_load += package.weight

                previous_index = index
                index = solution.Value(routing.NextVar(index))
                route_travel_time += routing.GetArcCostForVehicle(previous_index, index, vehicle_id)

            output["routes"][self.trucks[vehicle_id].id] = {
                "packages": route,
                "travel_time": route_travel_time,
                "load": route_load
            }
            total_travel_time += route_travel_time
        output["total_travel_time"] = total_travel_time
        return output
