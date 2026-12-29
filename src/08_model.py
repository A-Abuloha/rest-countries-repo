import os
import numpy as np
import pandas as pd
from sklearn.compose import make_column_transformer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from sklearn.model_selection import KFold, cross_val_predict, cross_validate, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder

# Goal: predict GDP per capita from basic facts about a country
# Model: Linear Regression, trained on the log of GDP per capita

# 1. Load the data
df = pd.read_csv("data/features/countries_features.csv")

# 2. Prepare the columns the model needs
df["Log GDP"] = np.log10(df["GDP_per_capita"])
df["Log Area"] = np.log10(df["Area"])
df["Distance from Equator"] = df["Latitude"].abs()
df["Shared Currency"] = df["Shared Currency"].astype(int)
df["Is Island"] = df["Is Island"].astype(int)

# 3. Separate the countries with a GDP value from the ones without
# Antarctic places are left out: the model has no Antarctic GDP to learn from
known = df[df["GDP_per_capita"].notna()].copy()
unknown = df[df["GDP_per_capita"].isna() & (df["Region"] != "Antarctic")].copy()
print(f"Countries with GDP: {len(known)}, countries to estimate: {len(unknown)}")

# 4. Choose the inputs (X) and the target (y)
inputs = ["Subregion", "Distance from Equator", "Log Area", "Shared Currency", "Is Island"]
X = known[inputs]
y = known["Log GDP"]

# 5. Build the model: turn Subregion into 0/1 columns, then fit a linear regression
encoder = make_column_transformer(
    (OneHotEncoder(handle_unknown="ignore"), ["Subregion"]),
    remainder="passthrough"
)
model = make_pipeline(encoder, LinearRegression())

# 6. Main test: train on 80% of the countries, test on the other 20%
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model.fit(X_train, y_train)
predictions = model.predict(X_test)

r2 = r2_score(y_test, predictions)
rmse = np.sqrt(((y_test - predictions) ** 2).mean())
baseline_rmse = np.sqrt(((y_test - y_train.mean()) ** 2).mean())

print(f"\n80/20 test ({len(X_train)} train, {len(X_test)} test)")
print(f"Model R2: {r2:.2f}")
print(f"Model RMSE: {rmse:.2f} (off by about {10 ** rmse:.1f}x)")
print(f"Average guess RMSE: {baseline_rmse:.2f} (off by about {10 ** baseline_rmse:.1f}x)")

# 7. Extra check: 5-fold cross-validation, each country is tested exactly once
folds = KFold(n_splits=5, shuffle=True, random_state=42)
scores = cross_validate(model, X, y, cv=folds, scoring=["r2", "neg_root_mean_squared_error"])
cv_r2 = scores["test_r2"]
cv_rmse = -scores["test_neg_root_mean_squared_error"]

print("\n5-fold cross-validation")
print(f"R2 per fold: {cv_r2.round(2)}")
print(f"R2 average: {cv_r2.mean():.2f}")
print(f"RMSE average: {cv_rmse.mean():.2f} (off by about {10 ** cv_rmse.mean():.1f}x)")

# 8. Predictions for the known countries, each made by a model that did not see that country
known["Predicted GDP"] = 10 ** cross_val_predict(model, X, y, cv=folds)
known["Type"] = "Known"

# 9. Final model: train on all known countries, then estimate the missing ones
model.fit(X, y)
unknown["Predicted GDP"] = 10 ** model.predict(unknown[inputs])
unknown["Type"] = "Estimated"

# 10. Add the predictions to the full table and save it as a new file for the dashboard
results = pd.concat([known, unknown])[["Country", "Predicted GDP", "Type"]]
final = pd.read_csv("data/features/countries_features.csv")
final = final.merge(results, on="Country", how="left")
final["Type"] = final["Type"].fillna("No estimate")

os.makedirs("data/model", exist_ok=True)
final.to_csv("data/model/countries_predictions.csv", index=False)
print(f"\nSaved {final.shape[0]} rows and {final.shape[1]} columns to data/model/countries_predictions.csv")

scores = pd.DataFrame({
    "Model": ["Linear Regression", "Average guess"],
    "R2": [r2, r2_score(y_test, [y_train.mean()] * len(y_test))],
    "RMSE": [rmse, baseline_rmse]
})
scores.to_csv("data/model/model_scores.csv", index=False)
print(scores)