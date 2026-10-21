# Book Sales Prediction

<div align="center">

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-API-009688?logo=fastapi&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-regression-F7931E?logo=scikitlearn&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-scraping-43B02A?logo=selenium&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

</div>

A machine learning project that explores book sales data collected from Kitapyurdu.com, compares regression models, and exposes a saved Gradient Boosting model through a small FastAPI app.

The repository includes the scraping code, 1,497-row dataset versions, an analysis notebook, model comparison charts, a browser UI, and the trained API artifacts.

## Project workflow

```text
Kitapyurdu pages → scraped CSV → cleaning and feature preparation
                 → compare regression models → save Gradient Boosting model
                 → FastAPI prediction endpoint + HTML form
```

The prediction target is `Toplam Satılma Sayısı` (total sales). Available inputs include book price and dimensions, page count, ratings, review and favorite counts, reading-list counts, and encoded publisher/category fields.

## Screenshots

The gallery uses the screenshots already in `images/`; the original image files are kept as-is.

<table>
  <tr>
    <td align="center"><strong>Book data source</strong><br><img src="images/book.png" alt="Example book listing and its sales-related fields" width="420"></td>
    <td align="center"><strong>Scraped dataset</strong><br><img src="images/firstdata.png" alt="Collected book records in a spreadsheet" width="420"></td>
  </tr>
  <tr>
    <td align="center"><strong>Scraping run</strong><br><img src="images/scraping1.png" alt="Browser and terminal during data collection" width="420"></td>
    <td align="center"><strong>Scraped book records</strong><br><img src="images/scraping2.png" alt="Scraping progress and collected book list" width="420"></td>
  </tr>
  <tr>
    <td align="center"><strong>Prediction interface</strong><br><img src="images/frontend.png" alt="Book sales prediction form and result" width="420"></td>
    <td align="center"><strong>FastAPI prediction request</strong><br><img src="images/terminalapi.png" alt="FastAPI server and prediction requests in the terminal" width="420"></td>
  </tr>
</table>

## Model comparison

`MLTraining/comparing10algorithm.py` compares ten regressors using an 80/20 train/test split: Linear Regression, Ridge, Lasso, ElasticNet, KNN, Decision Tree, Random Forest, Gradient Boosting, XGBoost, and LightGBM. It reports R², adjusted R², MAE, RMSE, median absolute error, and training time.

In the saved notebook comparison for `kitapyurdu_dataset_v4-nokagitcinsiFinal.csv`, Gradient Boosting recorded R² **0.7560**, MAE **0.0965**, and RMSE **0.1485**. These are results from the project's recorded split and data preparation; they are not a guarantee of performance on new data.

<table>
  <tr>
    <td align="center"><strong>R²</strong><br><img src="MLTraining/visualResults-v4nokagitcinsiFinal/model_comparison_r_squared.png" alt="Regression model comparison by R squared" width="420"></td>
    <td align="center"><strong>RMSE</strong><br><img src="MLTraining/visualResults-v4nokagitcinsiFinal/model_comparison_rmse.png" alt="Regression model comparison by RMSE" width="420"></td>
  </tr>
  <tr>
    <td align="center"><strong>MAE</strong><br><img src="MLTraining/visualResults-v4nokagitcinsiFinal/model_comparison_mae.png" alt="Regression model comparison by MAE" width="420"></td>
    <td align="center"><strong>Adjusted R²</strong><br><img src="MLTraining/visualResults-v4nokagitcinsiFinal/model_comparison_adj._r_squared.png" alt="Regression model comparison by adjusted R squared" width="420"></td>
  </tr>
</table>

## Repository layout

```text
datasetVersions/   Raw and processed CSV versions (1,497 records each)
scraping/          Selenium and BeautifulSoup collection script
MLTraining/       Ten-model comparison script and result charts
MLDeploymentAPI/  FastAPI app, HTML interface, model, scaler, and feature list
visualization_*/  Correlation, distribution, and preprocessing plots
docandsteps.ipynb  Detailed data preparation and modeling notebook
images/            Existing project screenshots used above
```

The deployment API loads its pre-trained files from `MLDeploymentAPI/`: `gbr_model.joblib`, `scaler.joblib`, and `model_features.json`. The feature list contains the expected input columns and order.

## Run the prediction API

Requires Python 3.9 or later. From the repository root:

```bash
python -m venv .venv
```

Activate the virtual environment, then install the API dependencies and start the app:

```bash
python -m pip install -r MLDeploymentAPI/requirements.txt
cd MLDeploymentAPI
uvicorn main:app --reload
```

Open [http://localhost:8000](http://localhost:8000) for the HTML form. Interactive API documentation is at [http://localhost:8000/docs](http://localhost:8000/docs), and `GET /features` returns the model's feature list.

### Prediction request

`POST /predict` accepts a `features` object with all fields returned by `GET /features`:

```json
{
  "features": {
    "Favorilere Ekleyen Kişi Sayısı": 5000,
    "Liste Fiyatı": 150.0,
    "Sayfa Sayısı": 420
  }
}
```

The example is abbreviated; the API expects the complete feature set. A successful response has the form:

```json
{
  "tahmin_edilen_satis": 1234.0
}
```

## Retrain or compare models

The deployment model training script reads `datasetVersions/kitapyurdu_dataset_v3-nokagitcinsi.csv` and writes the model artifacts into `MLDeploymentAPI/`. From the repository root, run:

```bash
python -m pip install -r MLDeploymentAPI/requirements.txt
python MLDeploymentAPI/train_model.py
```

To run the ten-model comparison, install its additional packages (`xgboost`, `lightgbm`, `matplotlib`, and `seaborn`), then set `INPUT_CSV_PATH` and `OUTPUT_VIZ_DIR` at the bottom of `MLTraining/comparing10algorithm.py` to the dataset and output directory you want to use.

## Data collection

The scraper uses Selenium and BeautifulSoup to collect book metadata, prices, sales and review counts, ratings, dimensions, and reading-list counts. Scraping depends on the current structure and availability of Kitapyurdu.com; the selectors may need changes if the site changes. The repository also includes already-collected data, so scraping is optional for exploring the notebook or running the API.

To install scraper dependencies and start a collection run:

```bash
python -m pip install -r scraping/requirements.txt
cd scraping
python scraping.py
```

## Data analysis

The notebook documents the preprocessing steps and dataset variants. The visualization folders contain correlation plots, pair plots, and before/after distribution charts. The `datasetVersions/` directory contains raw and processed CSVs, including variants with fewer categorical fields.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
