import pandas as pd

houses = pd.read_csv("data/raw/houses_raw.csv")

houses = houses.rename(columns = str.lower)

houses = houses.drop(columns = ["heat"])


# ------------------------------------------------------------------------------
raw = pd.read_csv("data/raw/houses_raw.csv")
raw = raw.rename(columns = str.lower)