import pandas as pd

df = pd.read_csv("data/features/countries_features.csv")
withGdp = df[df["GDP_per_capita"].notna()]
noGdp = df[df["GDP_per_capita"].isna()]
print(f"Countries: {len(df)}, with GDP: {len(withGdp)}, without GDP: {len(noGdp)}\n")

print(f"Population Density median: {df['Population Density'].median():.1f}")
print(f"Highest density: {df.loc[df['Population Density'].idxmax(), 'Country']} ({df['Population Density'].max():.0f})")
print(f"Total GDP empty: {df['Total GDP'].isna().sum()}")
print(f"Normalized Population = 1: {df.loc[df['Normalized Population'].idxmax(), 'Country']}")
print(f"Normalized Population median: {df['Normalized Population'].median():.3f}")
print(f"Islands: {df['Is Island'].sum()}")
print(f"Multilingual: {df['Multilingual'].sum()}")
print(f"Shared Currency: {df['Shared Currency'].sum()}")
print(f"Size Category:\n{df['Size Category'].value_counts()}\n")

print(f"GDP per capita mean: {withGdp['GDP_per_capita'].mean():.0f}")
print(f"GDP per capita median: {withGdp['GDP_per_capita'].median():.0f}")
print(f"GDP per capita skewness: {withGdp['GDP_per_capita'].skew():.2f}\n")

for column in ["Region", "Shared Currency", "Is Island", "Size Category", "Multilingual"]:
    print(f"GDP per capita by {column}:")
    print(withGdp.groupby(column)["GDP_per_capita"].agg(["mean", "median", "count"]).round(0))
    print()

currencies = df["Currencies"].str.split(", ").explode()
print(f"Most shared currencies:\n{currencies[currencies != 'No currency'].value_counts().head(2)}\n")

print(f"Pearson correlation: {withGdp['Population Density'].corr(withGdp['GDP_per_capita']):.2f}")
print(f"Spearman correlation: {withGdp['Population Density'].corr(withGdp['GDP_per_capita'], method='spearman'):.2f}\n")

top5 = df.nlargest(5, "Total GDP")
print(f"Top 5 economies: {list(top5['Country'])}")
print(f"Share of all GDP: {top5['Total GDP'].sum() / df['Total GDP'].sum():.0%}\n")

scores = pd.read_csv("data/model/model_scores.csv")
for i in range(len(scores)):
    print(f"{scores['Model'][i]}: R2 {scores['R2'][i]:.2f}, RMSE {scores['RMSE'][i]:.2f}, off by about {10 ** scores['RMSE'][i]:.1f}x")

predictions = pd.read_csv("data/model/countries_predictions.csv")
print(f"\nPrediction types:\n{predictions['Type'].value_counts()}\n")
known = predictions[predictions["Type"] == "Known"]
print(known[known["Country"].isin(["Singapore", "Palestine"])][["Country", "GDP_per_capita", "Predicted GDP"]].round(0))

print(f"\nWithout GDP: {noGdp['Dependency'].sum()} dependencies, {noGdp['Disputed'].sum()} disputed")