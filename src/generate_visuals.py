"""
Black Friday Sales Analytics — Standalone EDA, Feature Engineering, Hypothesis Testing & Chart Generator
Runs directly against data/Cleaned_Black_Friday_Data.csv without requiring a local MySQL instance.
"""
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "Cleaned_Black_Friday_Data.csv"
ASSETS_DIR = BASE_DIR / "assets"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)

df = pd.read_csv(DATA_PATH)
print(f"Loaded {len(df):,} rows, {df['User_ID'].nunique():,} users, {df['Product_ID'].nunique():,} SKUs")
print(f"Gross Revenue: {df['Purchase'].sum():,.0f} | Mean Purchase: {df['Purchase'].mean():,.2f}")

# Feature Engineering (same logic as notebook)
clv_df = df.groupby("User_ID")["Purchase"].agg(total_spend="sum", transaction_count="count").reset_index()
clv_df["CLV"] = clv_df["total_spend"] / clv_df["transaction_count"]
df = df.merge(clv_df[["User_ID", "CLV"]], on="User_ID", how="left")

cat_breadth = df.groupby("User_ID")["Product_Category_1"].nunique().reset_index(name="Category_Breadth")
df = df.merge(cat_breadth, on="User_ID", how="left")

df["Stay_Years_Numeric"] = (
    df["Stay_In_Current_City_Years"].astype(str).str.replace("+", "", regex=False).astype(float)
)
avg_purchase_user = df.groupby("User_ID")["Purchase"].transform("mean")
df["City_Loyalty_Index"] = avg_purchase_user * df["Stay_Years_Numeric"]

# Chart 1: Average Spending by City Category and Gender
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="City_Category", y="Purchase", hue="Gender", estimator="mean", errorbar=None)
plt.title("Average Spending by City Category and Gender", fontweight="bold")
plt.xlabel("City Category")
plt.ylabel("Average Purchase Value (INR)")
plt.tight_layout()
plt.savefig(ASSETS_DIR / "01_avg_spend_city_gender.png", dpi=200)
plt.close()

# Chart 2: Top 10 Product Category 1 by Total Sales Volume
top_p1 = df.groupby("Product_Category_1")["Purchase"].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(10, 5))
sns.barplot(x=top_p1.index.astype(str), y=top_p1.values / 1e6, hue=top_p1.index.astype(str), palette="Blues_r", legend=False)
plt.title("Top 10 Product Category 1 by Total Sales Volume (Million INR)", fontweight="bold")
plt.xlabel("Product Category 1 ID")
plt.ylabel("Total Sales (Million INR)")
plt.tight_layout()
plt.savefig(ASSETS_DIR / "02_top_product_categories.png", dpi=200)
plt.close()

# Chart 3: Purchase Value Distribution across Age Groups & City Categories
fig, axes = plt.subplots(1, 3, figsize=(18, 5))
age_order = sorted(df["Age"].unique())
sns.boxplot(ax=axes[0], data=df, x="Age", y="Purchase", order=age_order, hue="Age", palette="Set2", legend=False)
axes[0].set_title("Purchase Distribution by Age Group")
sns.boxplot(ax=axes[1], data=df, x="City_Category", y="Purchase", order=["A", "B", "C"], hue="City_Category", palette="Set1", legend=False)
axes[1].set_title("Purchase Distribution by City Category")
sns.boxplot(ax=axes[2], data=df, x="Marital_Status", y="Purchase", hue="Marital_Status", palette="Pastel1", legend=False)
axes[2].set_title("Purchase Distribution by Marital Status (0=Single, 1=Married)")
plt.tight_layout()
plt.savefig(ASSETS_DIR / "03_purchase_boxplots_demographics.png", dpi=200)
plt.close()

# Chart 4: Correlation Matrix
plt.figure(figsize=(8, 6))
numeric_cols = ["Purchase", "CLV", "Category_Breadth", "Stay_Years_Numeric", "City_Loyalty_Index", "Occupation"]
corr = df[numeric_cols].corr()
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f", linewidths=0.5)
plt.title("Correlation Matrix: Demographics & Engineered Features vs Purchase", fontweight="bold")
plt.tight_layout()
plt.savefig(ASSETS_DIR / "04_correlation_heatmap.png", dpi=200)
plt.close()

# Chart 5: Checkout Multiplicity (Single vs Multi-Category Basket Rates)
cat2_active = (df["Product_Category_2"].fillna(0) > 0).astype(int)
cat3_active = (df["Product_Category_3"].fillna(0) > 0).astype(int)
df["Category_Count"] = 1 + cat2_active + cat3_active
category_shares = (df["Category_Count"].value_counts(normalize=True) * 100).sort_index()

plt.figure(figsize=(8, 5))
ax = sns.barplot(x=category_shares.index.astype(str), y=category_shares.values, hue=category_shares.index.astype(str), palette=["#0B2545", "#134074", "#8DA9C4"], legend=False)
plt.title("Checkout Multiplicity: Single vs. Multi-Category Basket Rates", fontsize=13, fontweight="bold", pad=15)
plt.xlabel("Number of Product Categories in Transaction", fontsize=11)
plt.ylabel("Percentage of Total Checkouts (%)", fontsize=11)
ax.set_xticks([0, 1, 2])
ax.set_xticklabels(["1 Category Only\n(Underutilized)", "2 Categories", "3 Categories"])
for p in ax.patches:
    ax.annotate(f"{p.get_height():.1f}%", (p.get_x() + p.get_width() / 2.0, p.get_height()),
                ha="center", va="center", xytext=(0, 8), textcoords="offset points", fontweight="bold")
plt.tight_layout()
plt.savefig(ASSETS_DIR / "05_category_penetration.png", dpi=200)
plt.close()

# Statistical Tests
t_g, p_g = stats.ttest_ind(df[df["Gender"] == "M"]["Purchase"], df[df["Gender"] == "F"]["Purchase"], equal_var=False)
t_m, p_m = stats.ttest_ind(df[df["Marital_Status"] == 0]["Purchase"], df[df["Marital_Status"] == 1]["Purchase"], equal_var=False)
f_a, p_a = stats.f_oneway(*[g["Purchase"].values for _, g in df.groupby("Age")])
f_c, p_c = stats.f_oneway(*[g["Purchase"].values for _, g in df.groupby("City_Category")])
print(f"Gender t-test: t={t_g:.4f}, p={p_g:.4e}")
print(f"Marital t-test: t={t_m:.4f}, p={p_m:.4e}")
print(f"Age ANOVA: F={f_a:.4f}, p={p_a:.4e}")
print(f"City ANOVA: F={f_c:.4f}, p={p_c:.4e}")
print("Charts saved to:", ASSETS_DIR)
