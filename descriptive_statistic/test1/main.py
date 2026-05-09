import pandas as pd


df = pd.read_csv("./patients.csv")

print(df.describe())

print(df.select_dtypes(include="number").corr())
