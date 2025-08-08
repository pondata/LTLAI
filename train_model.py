import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import joblib

def train_model(filename="trips.csv", model_output="travel_model.joblib"):
    """
    Trains a travel time prediction model and saves it to a file.
    """
    # Load the dataset
    data = pd.read_csv(filename)

    # Define features and target
    features = ["start_x", "start_y", "end_x", "end_y", "time_of_day"]
    target = "travel_time"

    X = data[features]
    y = data[target]

    # Split data into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Initialize and train the model
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    # Evaluate the model
    score = model.score(X_test, y_test)
    print(f"Model R^2 score: {score:.4f}")

    # Save the trained model
    joblib.dump(model, model_output)
    print(f"Model saved to {model_output}")

if __name__ == "__main__":
    train_model()
