import pandas as pd

print(pd.__version__)

df = pd.read_csv(
    "scraper/data/raw/emergencia_indeci.csv",
    sep=";",
    encoding="cp1252"
)