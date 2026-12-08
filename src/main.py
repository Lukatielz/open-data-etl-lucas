from pathlib import Path
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris(as_frame=True)
df = iris.frame.copy()
print("Raw shape:", df.shape)
print(df.head().to_string(index=False))

df.columns = ["sepal_length_cm", "sepal_width_cm",
              "petal_length_cm", "petal_width_cm", "species"]
df["species"] = df["species"].map(dict(enumerate(iris.target_names)))
print("Missing values:", df.isna().sum().sum())
df = df.dropna().copy()
df["petal_area_proxy_cm2"] = (
    df["petal_length_cm"] * df["petal_width_cm"]
).round(2)
df = df.sort_values(["species", "petal_length_cm"]).reset_index(drop=True)
print("Clean shape:", df.shape)
print(df.head().to_string(index=False))

output = Path("data/processed/output.csv")
output.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output, index=False)
print("Saved:", output)
print("Rows saved:", len(pd.read_csv(output)))

summary = df.groupby("species").agg(
    records=("species", "size"),
    mean_petal_length_cm=("petal_length_cm", "mean"),
    mean_area_proxy_cm2=("petal_area_proxy_cm2", "mean")
).round(2)
print(summary.to_string())
assert len(df) == 150
assert not df.isna().any().any()
assert pd.read_csv(output).shape == (150, 6)
