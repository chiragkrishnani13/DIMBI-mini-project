# --- Import libraries
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# --- Load dataset (if not already loaded)
df = pd.read_csv("Walmart.csv")

# --- Convert Date properly
df['Date'] = pd.to_datetime(df['Date'], dayfirst=True, errors='coerce')

# --- Sort by Date
df.sort_values(by='Date', inplace=True)

# Set default plot style
sns.set(style="whitegrid", palette="coolwarm")

# =============================
# 1️⃣ Sales vs Temperature (Weather Impact)
# =============================
plt.figure(figsize=(10,6))
sns.scatterplot(x='Temperature', y='Weekly_Sales', data=df)
plt.title("🌡️ Sales vs Temperature (Weather Impact)", fontsize=15)
plt.xlabel("Temperature (°F)")
plt.ylabel("Weekly Sales")
plt.show()

# You can also see trend with a regression line
plt.figure(figsize=(10,6))
sns.regplot(x='Temperature', y='Weekly_Sales', data=df, scatter_kws={'alpha':0.4})
plt.title("📈 Regression: Sales vs Temperature", fontsize=15)
plt.xlabel("Temperature (°F)")
plt.ylabel("Weekly Sales")
plt.show()

# =============================
# 2️⃣ Sales vs Holiday_Flag (Holiday Impact)
# =============================
plt.figure(figsize=(8,5))
sns.boxplot(x='Holiday_Flag', y='Weekly_Sales', data=df)
plt.title("🎉 Sales vs Holiday_Flag (Holiday Impact)", fontsize=15)
plt.xlabel("Holiday Flag (0 = No Holiday, 1 = Holiday Week)")
plt.ylabel("Weekly Sales")
plt.show()

# =============================
# 3️⃣ Sales Trend per Store
# =============================
plt.figure(figsize=(12,6))
sns.lineplot(x='Date', y='Weekly_Sales', hue='Store', data=df, legend=False)
plt.title("🏬 Sales Trend per Store", fontsize=15)
plt.xlabel("Date")
plt.ylabel("Weekly Sales")
plt.show()
