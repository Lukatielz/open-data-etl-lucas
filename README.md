# Iris ETL mini-project

## Source
[UCI Iris dataset](https://archive.ics.uci.edu/dataset/53/iris), loaded from the bundled [scikit-learn dataset](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html). No API key needed.

## Run locally
From the project root, run:
```bash
pip install -r requirements.txt
python -m src.main
```
Alternatively open `iris_etl.ipynb` in Google Colab and run all cells.

## ETL steps
1. Extract 150 flower observations.
2. Rename columns, map species labels, check missing values, compute a petal area proxy and sort rows.
3. Load the cleaned data into `data/processed/output.csv`.
4. Validate row count, column count and missing values; summarize by species.

## Output
150 rows, six columns: sepal length and width, petal length and width (cm), species and petal area proxy (cm²). Each species has 50 observations. The proxy is length multiplied by width, not measured area.

Example output:
```csv
sepal_length_cm,sepal_width_cm,petal_length_cm,petal_width_cm,species,petal_area_proxy_cm2
4.6,3.6,1.0,0.2,setosa,0.2
4.3,3.0,1.1,0.1,setosa,0.11
5.8,4.0,1.2,0.2,setosa,0.24
```
