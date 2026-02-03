import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv('drug200.csv')

# Set aesthetic style
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = (15, 12)

# Create a multi-plot figure
fig, axes = plt.subplots(3, 2, figsize=(18, 18))
plt.subplots_adjust(hspace=0.4, wspace=0.3)

# 1. Distribution of Target Variable (Drug)
sns.countplot(x='Drug', data=df, ax=axes[0, 0], palette='viridis')
axes[0, 0].set_title('Distribution of Drugs', fontsize=15)
axes[0, 0].set_xlabel('Drug Type', fontsize=12)
axes[0, 0].set_ylabel('Count', fontsize=12)

# 2. Age Distribution
sns.histplot(df['Age'], bins=20, kde=True, ax=axes[0, 1], color='skyblue')
axes[0, 1].set_title('Distribution of Age', fontsize=15)
axes[0, 1].set_xlabel('Age', fontsize=12)

# 3. Na_to_K Distribution by Drug
sns.swarmplot(x='Drug', y='Na_to_K', data=df, ax=axes[1, 0], palette='Set2')
axes[1, 0].set_title('Na_to_K Ratio by Drug Type', fontsize=15)

# 4. BP vs Drug
sns.countplot(x='BP', hue='Drug', data=df, ax=axes[1, 1], palette='rocket')
axes[1, 1].set_title('Blood Pressure vs Drug Type', fontsize=15)

# 5. Cholesterol vs Drug
sns.countplot(x='Cholesterol', hue='Drug', data=df, ax=axes[2, 0], palette='mako')
axes[2, 0].set_title('Cholesterol vs Drug Type', fontsize=15)

# 6. Age vs Na_to_K (Scatter Plot)
sns.scatterplot(x='Age', y='Na_to_K', hue='Drug', data=df, ax=axes[2, 1], palette='bright', s=100)
axes[2, 1].set_title('Age vs Na_to_K Ratio', fontsize=15)

plt.tight_layout()
plt.savefig('eda_plots.png', dpi=300)
print("EDA plots saved as 'eda_plots.png'")

# Correlation Heatmap for Numerical Features
plt.figure(figsize=(10, 8))
numeric_df = df.copy()
from sklearn.preprocessing import LabelEncoder
le = LabelEncoder()
for col in ['Sex', 'BP', 'Cholesterol', 'Drug']:
    numeric_df[col] = le.fit_transform(numeric_df[col])

sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm', fmt='.2f')
plt.title('Correlation Heatmap', fontsize=15)
plt.savefig('correlation_heatmap.png')
print("Correlation heatmap saved as 'correlation_heatmap.png'")

# Summary Statistics
print("\n--- Summary Statistics ---")
print(df.describe())
print("\n--- Categorical Feature Counts ---")
for col in ['Sex', 'BP', 'Cholesterol']:
    print(f"\n{col} counts:")
    print(df[col].value_counts())
