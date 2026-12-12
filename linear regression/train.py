
import argparse
import csv
from pathlib import Path
from estimate import predictedPrice

parser = argparse.ArgumentParser()
parser.add_argument("--visualize", action="store_true", help="show the data and fitted line")
args = parser.parse_args()

RATE = 0.01
MILEAGE_SCALE = 100_000
TRAINING_ROUNDS = 10_000
DATA_DIR = Path(__file__).resolve().parent / "data"
data: list[tuple] = []
with open(DATA_DIR / "data.csv", "r") as f:
    dataReader = csv.reader(f)
    next(dataReader)  # Skip the header
    data = [[float(value) for value in row] for row in dataReader]

# Error is estimated price - actual price, matching the gradient formula.
def calculateErrorTable(theta0, theta1):
    table: list[list[float]] = []
    for row in data:
        scaledMileage = row[0] / MILEAGE_SCALE
        error = predictedPrice(scaledMileage, theta0, theta1) - row[1]
        table.append([error, error * scaledMileage])
    return table


def trainingRound(errorTable):
    theta0_update = RATE * (sum([row[0] for row in errorTable]))/len(data)
    theta1_update = RATE * (sum([row[1] for row in errorTable]))/len(data)
    return theta0_update, theta1_update

def saveTrainingResults(theta0, theta1):
    with open(DATA_DIR / "thetas.csv", 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['theta0', 'theta1'])
        writer.writerow([theta0, theta1])

theta0 = theta1 = 0.0
for _ in range(TRAINING_ROUNDS):
    # Calculate the error for each data point -> update theta0 and theta1 based on the average error.
    calculatedErrorTable = calculateErrorTable(theta0, theta1)
    theta0_update, theta1_update = trainingRound(calculatedErrorTable)
    theta0, theta1 = theta0 - theta0_update, theta1 - theta1_update

theta1 /= MILEAGE_SCALE
saveTrainingResults(theta0, theta1)

if args.visualize:
    import matplotlib.pyplot as plt

    mileage, prices = zip(*data)  # Split each data row into mileage and price values.
    plt.scatter(mileage, prices, label="Data")  # Draw each car as a dot.
    plt.plot((min(mileage), max(mileage)), (predictedPrice(min(mileage), theta0, theta1), predictedPrice(max(mileage), theta0, theta1)), label="Model")  # Draw the model's line across the mileage range.
    plt.xlabel("Mileage (km)")  # Label the horizontal axis.
    plt.ylabel("Price")  # Label the vertical axis.
    plt.legend()  # Show labels for the dots and line.
    plt.show()  # Display the graph.


