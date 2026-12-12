import csv
from pathlib import Path
from estimate import predictedPrice

DATA_DIR = Path(__file__).resolve().parent / "data"
THETA_FILE = DATA_DIR / "thetas.csv"
if not THETA_FILE.exists():
    raise SystemExit("No trained model found. Run `python train.py` first.")

data = []
with open(DATA_DIR / "data.csv", "r") as f:
    dataReader = csv.reader(f)
    next(dataReader)  # Skip the header
    data = [[float(value) for value in row] for row in dataReader]

predictions = [predictedPrice(mileage) for mileage, _ in data]
averageError = sum(abs(pred - actual) for pred, (_, actual) in zip(predictions, data)) / len(data)
print(f"Training-set mean absolute error: {averageError:.2f} price units (lower is better).")