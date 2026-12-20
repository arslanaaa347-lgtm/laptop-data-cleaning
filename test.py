import pandas as pd

(df := pd.read_csv("/home/arslan/Downloads/laptopData.csv").drop(columns="Unnamed: 0").dropna().drop_duplicates()).info(); df.to_csv("laptop_cleaned.csv", index=False)
