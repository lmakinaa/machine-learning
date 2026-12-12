# ft_linear_regression

A single-feature linear regression project that predicts a car's price from its mileage using gradient descent.

## Files

```text
ft_linear_regression/
├── data/
│   └── data.csv      # Mileage and actual-price training data
├── assets/
│   └── image.png     # Illustration of gradient-descent updates
├── estimate.py       # Prompts for mileage and predicts a price
├── train.py          # Trains the model and optionally plots it
├── requirements.txt  # Dependency for optional plotting
└── README.md
```

`train.py` generates `data/thetas.csv`; it is ignored by Git so a fresh checkout starts with both thetas at zero.

## Run

Run these commands from this directory:

```bash
python -m pip install -r requirements.txt
python train.py
python estimate.py
```

To display the data and fitted line while training, run `python train.py --visualize` instead. `train.py` starts with both thetas at zero, reads `data/data.csv`, and saves the learned values to `data/thetas.csv`. `estimate.py` prompts for a mileage and predicts its price; before training, it uses zero thetas.

The model is `estimated price = theta0 + theta1 * mileage`. Training scales mileage by 100,000 to keep gradient updates manageable; before saving, it converts `theta1` back so predictions can use mileage in kilometers.

## Training illustration

![Illustration of gradient-descent updates](assets/image.png)
