import pandas as pd 

# Features:
# 1. Population Density
# 2. Total GDP
# 3. Normalized Population
# 4. Is Island
# 5. Multilingual
# 6. Shared Currency
# 7. Size Category

df = pd.read_csv("data/clean/countries_enriched.csv")
print(f"DataFrame loaded, Shape: ({df.shape[0]},{df.shape[1]})\n")


# 1. Population Density
# Density = Population / Area
df["Population Density"] = df["Population"] / df["Area"]
print("Population Density completed\n")

# 2. Total GDP
# Total GDP = GDP per capita * Population
df["Total GDP"] = df["GDP_per_capita"] * df["Population"]
print("Total GDP completed\n")

# 3. Normalized Population
# Normalized = (x - min(x)) / (max(x) - min(x))
df["Normalized Population"] = ( df["Population"] - df["Population"].min() ) / ( df["Population"].max() - df["Population"].min())
print("Normalized Population completed\n")

# 4. Is Island
# True --> Number of borders == 0
# False --> Number of borders > 0 or simply otherwise 
df["Is Island"] = (df["Number of Borders"] == 0) & (df["Country"] != "Antarctica")
print(f"Is Island completed, Number of islands: {df['Is Island'].sum()}\n")

# 5. Multilingual
# True --> Num of languages > 1
# False otherwise
df["Multilingual"] = df["Number of Languages"] > 1
print(f"Multilingual completed, Number of Multilinguals: {df['Multilingual'].sum()}\n")

# 6. Shared Currency
# True --> The currency is used by more than 1 country
# False otherwise
currencyCounts = {}
for curr in df["Currencies"]:
    for cur in curr.split(", "):
        currencyCounts[cur] = currencyCounts.get(cur, 0) + 1

sharedList = []
for curr in df["Currencies"]:
    shared = False
    for cur in curr.split(", "):
        if currencyCounts[cur] > 1 and cur != "No currency":
            shared = True
    sharedList.append(shared)
df["Shared Currency"] = sharedList
print(f"Shared currency completed, Number of countries with a shared currency: {df['Shared Currency'].sum()}\n")

# 7. Size Category
# Micro: up to 1,000 
# Small: 1,000 to 50,000
# Medium: 50,000 to 500,000
# Large: over 500,000
labels = ["Micro", "Small", "Medium", "Large"]
bins = [-1, 1_000, 50_000, 500_000, float("inf")]
df["Size Category"] = pd.cut(df["Area"], bins=bins, labels=labels)
print(f"Size Category completed\n{df['Size Category'].value_counts()}\n")



df.to_csv("data/features/countries_features.csv", index=False)
print(f"Saved {df.shape[0]} rows and {df.shape[1]} columns to data/features/countries_features.csv")