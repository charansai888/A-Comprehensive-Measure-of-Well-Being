import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("Loading dataset for EDA...")
df = pd.read_csv('hdi_dataset.csv')

# Create a directory to save plots if it doesn't exist
os.makedirs('static/plots', exist_ok=True)

# 1. Distribution of HDI Tiers
plt.figure(figsize=(8, 6))
sns.countplot(x='HDI_Tier', data=df, order=['Very High', 'High', 'Medium', 'Low'], palette='viridis')
plt.title('Distribution of HDI Tiers')
plt.xlabel('HDI Tier')
plt.ylabel('Count')
plt.savefig('static/plots/hdi_distribution.png')
plt.close()

# 2. Pairplot to understand feature relationships
plt.figure(figsize=(10, 8))
sns.pairplot(df, hue='HDI_Tier', palette='viridis')
plt.savefig('static/plots/feature_relationships.png')
plt.close()

# 3. Correlation Heatmap
plt.figure(figsize=(8, 6))
# Exclude the categorical column for correlation
numeric_df = df.drop('HDI_Tier', axis=1)
correlation_matrix = numeric_df.corr()
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f")
plt.title('Feature Correlation Heatmap')
plt.savefig('static/plots/correlation_heatmap.png')
plt.close()

print("Exploratory Data Analysis complete. Plots saved in 'static/plots/' directory.")
