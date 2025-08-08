import csv
import random
import math

def generate_synthetic_data(num_samples=1000, filename="trips.csv"):
    """
    Generates a synthetic dataset of trips and saves it to a CSV file.
    """
    fieldnames = [
        "start_x", "start_y", "end_x", "end_y",
        "time_of_day", "travel_time"
    ]

    with open(filename, 'w', newline='') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()

        for _ in range(num_samples):
            start_x = random.uniform(-100, 100)
            start_y = random.uniform(-100, 100)
            end_x = random.uniform(-100, 100)
            end_y = random.uniform(-100, 100)

            time_of_day = random.randint(0, 23)

            # Calculate distance
            distance = math.sqrt((end_x - start_x)**2 + (end_y - start_y)**2)

            # Simulate traffic
            peak_multiplier = 1.0
            if 7 <= time_of_day <= 9 or 16 <= time_of_day <= 18:
                peak_multiplier = 1.5 + random.uniform(-0.2, 0.2) # Peak hours

            # Calculate travel time
            noise = random.uniform(-5, 5)
            base_travel_time = distance * 1.2 # Base time per unit of distance
            travel_time = base_travel_time * peak_multiplier + noise

            # Ensure travel time is not negative
            travel_time = max(0, travel_time)

            writer.writerow({
                "start_x": start_x,
                "start_y": start_y,
                "end_x": end_x,
                "end_y": end_y,
                "time_of_day": time_of_day,
                "travel_time": travel_time
            })

if __name__ == "__main__":
    generate_synthetic_data()
    print("Synthetic data generated in trips.csv")
