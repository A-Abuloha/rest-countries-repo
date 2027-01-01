# REST Countries – Data Engineering Project

A data pipeline for 254 countries and territories from the REST Countries API, enriched with World Bank GDP per capita. Built as part of the Data Engineering course project. It extracts, cleans, enriches and visualizes the data, engineers 7 new features, trains a baseline model to predict GDP per capita, and shows everything in an interactive Streamlit dashboard.

## Data

- Source 1: REST Countries API (v5), 254 countries and territories

- Source 2: World Bank GDP per capita (current US$, 2023), joined by ISO3 code, 202 countries have it

- Features: 7 engineered features, see `src/07_features.py`

- Model: Linear Regression predicting GDP per capita (log scale), compared to a baseline that always guesses the average

## Setup

```
pip install -r requirements.txt
```

Put your REST Countries API key in `src/01_extract.py` (it's a placeholder in the repo).

## Run the pipeline

Run the scripts in order from the main folder:

```
python src/01_extract.py
python src/02_flatten.py
python src/03_profile.py
python src/04_clean.py
python src/05_enrich.py
python src/06_visualize.py
python src/07_features.py
python src/08_model.py
python src/09_stats.py
```

## Run the dashboard

Run it from the main folder after the pipeline:

```
python -m streamlit run app.py
```

Then open http://localhost:8501

## File Structure:<br><br>

### Main folder

- **README.md** --> Explains what the project is, how to install it and how to run it.

- **requirements.txt** --> The list of Python libraries the project needs so anyone can install them all in one go.

- **app.py** --> The Streamlit dashboard. It has sidebar filters (region, size category, sovereign only), a country table, a world map, 3 interactive charts and the model results. (Milestone 2)

### src/

- **01_extract.py** --> Connects to the REST Countries API, downloads all countries page by page and saves the raw JSON.

- **02_flatten.py** --> Turns the nested JSON (languages, currencies, borders) into one table, one row per country. We kept 22 columns: 18 fields from the API that our analysis uses and 4 we created (Parent ISO3 and the counts of languages, currencies and borders).

- **03_profile.py** --> Checks data quality: missing values, data types, summary statistics, outliers and region counts.

- **04_clean.py** --> Fixes missing and inconsistent values using the strategy we chose (drop, impute or flag).

- **05_enrich.py** --> Downloads GDP per capita from the World Bank and joins it to the countries by ISO code.

- **06_visualize.py** --> Creates the 7 exploratory charts and saves them in the figures folder.

- **07_features.py** --> Creates 7 new features: population density, total GDP, normalized population, is island, multilingual, shared currency and size category. (Milestone 2)

- **08_model.py** --> Trains a Linear Regression model to predict GDP per capita (log scale) and compares it to a baseline that always guesses the average, using R² and RMSE. It also estimates GDP for places without World Bank data. (Milestone 2)

- **09_stats.py** --> Prints every statistic used in the Milestone 2 report (medians by group, correlations, top 5 economies, model scores). (Milestone 2)

### data/

- **raw/rest_countries_data.json** --> The untouched data exactly as it came from the REST Countries API.

- **raw/worldbank_gdp_per_capita.csv** --> The GDP per capita data exactly as it came from the World Bank.

- **interim/rest_countries_raw.csv** --> The flattened table before cleaning.

- **clean/countries_clean.csv** --> The cleaned dataset.

- **clean/countries_enriched.csv** --> The cleaned dataset with GDP per capita added.

- **features/countries_features.csv** --> The enriched dataset with the 7 new features added. (Milestone 2)

- **model/countries_predictions.csv** --> The full table plus the model's predicted GDP per capita for each country (Known = has real GDP, Estimated = predicted for places without GDP). (Milestone 2)

- **model/model_scores.csv** --> R² and RMSE (log scale) of the model and the average-guess baseline on the test countries. (Milestone 2)

### figures/

- **01_population_by_region.png to 07_gini_by_region.png** --> The 7 exploratory charts used in the Milestone 1 report.

### report/

- **Rest-Countries Report.pdf** --> The Milestone 1 report.

- **Rest-Countries Project Report - Milestone 2.pdf** --> The Milestone 2 final report: features, findings, model results, limitations and ethics. (Milestone 2)

- **profile_output.txt** --> The full output of the profiling script.

### ai-logs/

- **milestone1/index.md** --> AI chats, which tool and what it helped with.

- **milestone2/index.md** --> AI chats for Milestone 2, which tool and what it helped with.