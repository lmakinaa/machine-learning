# estimate Price(mileage) = θ0 + (θ1 ∗ mileage)

import csv
from pathlib import Path

theta0 = theta1 = 0
try:
    thetaFile = Path(__file__).resolve().parent / "data" / "thetas.csv"
    with open(thetaFile, 'r') as f:
        data = csv.reader(f)
        header = next(data)
        theta0, theta1 = map(float, next(data))
except:
    pass

def predictedPrice(mileage, currentTheta0=theta0, currentTheta1=theta1):
    return currentTheta0 + (currentTheta1 * mileage)

if __name__ == "__main__":
    m = float(input("Input mileage: "))
    print(predictedPrice(m))