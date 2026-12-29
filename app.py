import streamlit as st
import pandas as pd

# Filters + Table
df = pd.read_csv("data/features/countries_features.csv")

st.title("REST Countries Dashboard")

st.sidebar.header("Filters")

regionList = sorted(df["Region"].unique())
regions = st.sidebar.multiselect("Region", regionList, default=regionList)

sizeList = ["Micro", "Small", "Medium", "Large"]
sizes = st.sidebar.multiselect("Size Category", sizeList, default=sizeList)

sovereignOnly = st.sidebar.checkbox("Sovereign countries only")

filtered = df[
    df["Region"].isin(regions) &
    df["Size Category"].isin(sizes)
]

if sovereignOnly:
    filtered = filtered[filtered["Sovereign"] == True]

if len(filtered) == 0:
    st.warning("No countries match your current filters.")
else:
    st.subheader("Countries")
    st.write(f"Showing {len(filtered)} of {len(df)} countries")
    st.dataframe(filtered[["Country", "Region", "Population", "Area", "Population Density", "Normalized Population", "GDP_per_capita", "Total GDP", "Size Category", "Is Island", "Multilingual", "Shared Currency"]])
    # Map
    st.subheader("World map")
    st.map(filtered, latitude="Latitude", longitude="Longitude")

    # Charts

    # Chart 1
    st.subheader("Average GDP per capita by region (USD)")
    gdpByRegion = filtered.groupby("Region")["GDP_per_capita"].mean().sort_values(ascending=False)
    st.bar_chart(gdpByRegion,
                horizontal=True,
                sort=False)
    # Chart 2
    st.subheader("Population density vs GDP per capita")
    st.scatter_chart(filtered,
                    x="Population Density",
                    y="GDP_per_capita",
                    color="Region",
                    x_label="Population Density",
                    y_label="GDP per capita (USD)")
    # Chart 3
    st.subheader("Average GDP per capita (USD): shared currency vs not")
    gdpByCurrency = filtered.groupby("Shared Currency")["GDP_per_capita"].mean()
    gdpByCurrency = gdpByCurrency.rename({False : "Own currency", True : "Shared currency"})
    st.bar_chart(gdpByCurrency,
                horizontal=True)

# Model results
st.subheader("Model results: predicting GDP per capita")
predictions = pd.read_csv("data/model/countries_predictions.csv")
modelScores = pd.read_csv("data/model/model_scores.csv")

modelRmse = modelScores["RMSE"][0]
baselineRmse = modelScores["RMSE"][1]
st.write(f"Scores on the test countries (log scale): RMSE {modelRmse:.2f} means predictions are off by about {10 ** modelRmse:.1f}x, vs {10 ** baselineRmse:.1f}x for the average guess.")
st.dataframe(modelScores.round(2))
st.caption("Note: R² and RMSE are calculated on log-transformed GDP per capita, not raw USD.")

knownCountries = predictions[(predictions["Type"] == "Known") & predictions["Region"].isin(regions)]
st.write("Dots closer to the diagonal (where actual = predicted) are more accurate predictions.")
st.scatter_chart(knownCountries,
                x="GDP_per_capita",
                y="Predicted GDP",
                color="Region",
                x_label="Actual GDP per capita (USD)",
                y_label="Predicted GDP per capita (USD)")