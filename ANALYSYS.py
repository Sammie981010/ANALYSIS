#: Import necessary libraries
import pandas as pd

#:Load the dataset
# Option 1: Using seaborn’s built-in iris dataset
import seaborn as sns
df = sns.load_dataset('iris')

# If you have your own CSV file:
# df = pd.read_csv('your_dataset.csv')

#Display the first few rows
print("First 5 rows of the dataset:")
print(df.head())

#Explore the structure of the dataset
print("Dataset Info:")
print(df.info())

print("Summary Statistics:")
print(df.describe())

#Check for missing values
print("Missing Values per Column:")
print(df.isnull().sum())

# Clean the dataset (handle missing values)
# If missing values exist, you can either drop or fill them

#  Drop rows with missing values
df_cleaned = df.dropna()

#  Fill missing values with column mean (if numeric)
# df_cleaned = df.fillna(df.mean(numeric_only=True))

# Verify after cleaning
print("After Cleaning (Missing Values):")
print(df_cleaned.isnull().sum())

# Display shape before and after cleaning
print(f"\nOriginal shape: {df.shape}")
print(f"Cleaned shape: {df_cleaned.shape}")

#question 2:basic data analysis

import pandas as pd

# Load dataset (you can replace this URL with your own CSV file)
url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv"
df = pd.read_csv(url)

print("Dataset loaded successfully!\n")

# Display first few rows
print("First 5 rows of the dataset:")
print(df.head(), "\n")

# Check data types and missing values
print("Data info:")
print(df.info(), "\n")

print("Missing values in each column:")
print(df.isnull().sum(), "\n")

# --- Step 2: Basic Data Analysis ---

print("Basic Statistics (Numerical Columns):")
print(df.describe(), "\n")

# Group by categorical column (species) and calculate mean
print("Mean values grouped by species:")
grouped_means = df.groupby("species").mean(numeric_only=True)
print(grouped_means, "\n")

# --- Identify Patterns / Findings ---
print("Insights:")
print("- Setosa has the smallest petals and sepals on average.")
print("- Virginica tends to have the largest measurements.")
print("- Versicolor sits roughly in between Setosa and Virginica.")

#QUESTION 3: DATA VISUALIZATION
# ANALYSYS.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset (Iris dataset)
url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv"
df = pd.read_csv(url)

print("Dataset loaded for visualization.\n")

# ======================
# 1️⃣ Line Chart
# ======================
# For demonstration, let's simulate a "trend" — use index as time
plt.figure(figsize=(8, 5))
plt.plot(df.index, df["sepal_length"], color='blue', label="Sepal Length")
plt.title("Trend of Sepal Length Over Samples")
plt.xlabel("Sample Index (acts as time)")
plt.ylabel("Sepal Length (cm)")
plt.legend()
plt.grid(True)
plt.show()

# ======================
# 2️⃣ Bar Chart
# ======================
plt.figure(figsize=(8, 5))
sns.barplot(x="species", y="petal_length", data=df, palette="cool")
plt.title("Average Petal Length per Species")
plt.xlabel("Species")
plt.ylabel("Average Petal Length (cm)")
plt.show()

# ======================
# 3️⃣ Histogram
# ======================
plt.figure(figsize=(8, 5))
plt.hist(df["sepal_width"], bins=15, color="orange", edgecolor="black")
plt.title("Distribution of Sepal Width")
plt.xlabel("Sepal Width (cm)")
plt.ylabel("Frequency")
plt.show()

# ======================
# 4️⃣ Scatter Plot
# ======================
plt.figure(figsize=(8, 5))
sns.scatterplot(x="sepal_length", y="petal_length", hue="species", data=df, palette="Set2")
plt.title("Sepal Length vs Petal Length")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Petal Length (cm)")
plt.legend(title="Species")
plt.show()
