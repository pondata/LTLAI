import math

class Location:
    """Represents a location with x and y coordinates."""
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance_to(self, other_location):
        """Calculates Euclidean distance to another location."""
        return math.sqrt((self.x - other_location.x)**2 + (self.y - other_location.y)**2)

    def __repr__(self):
        return f"Location(x={self.x}, y={self.y})"

class Package:
    """Represents a package to be delivered."""
    def __init__(self, id, location, weight):
        self.id = id
        self.location = location
        self.weight = weight

    def __repr__(self):
        return f"Package(id={self.id}, weight={self.weight})"

class Truck:
    """Represents a truck with a given capacity."""
    def __init__(self, id, capacity):
        self.id = id
        self.capacity = capacity

    def __repr__(self):
        return f"Truck(id={self.id}, capacity={self.capacity})"
