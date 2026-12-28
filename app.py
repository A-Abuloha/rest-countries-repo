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
    st.dataframe(filtered[["Country", "Region", "Population", "Area", "Population Density", "GDP_per_capita", "Size Category"]])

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