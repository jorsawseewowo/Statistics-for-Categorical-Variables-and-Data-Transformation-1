import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("Bestsellers with categories.csv")

df.isnull().sum()

print(df['Genre'].value_counts())
print(df['Genre'].mode()[0])

df['Genre'].value_counts().plot(kind='bar')
plt.show()

df['Genre'].value_counts().plot(kind='pie', autopct='%1.1f%%')
plt.show()

num_df = df.select_dtypes(include=['float64','int64'])
sns.boxplot(data=num_df)
plt.show()

normalized = (num_df - num_df.min()) / (num_df.max() - num_df.min())
standardized = (num_df - num_df.mean()) / num_df.std(ddof=0)

print(normalized.head())
print(standardized.head())