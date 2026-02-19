import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("students.csv")

df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(" ", "_")

df['average_grade'] = (df['g1'] + df['g2'] + df['g3']) / 3

# ⭐ SHOW DATA
print("\nFIRST 5 ROWS:\n")
print(df.head())

print("\nDATASET INFO:\n")
print(df.info())

print("\nSTATISTICS:\n")
print(df.describe())

# ⭐ PLOTS
plt.figure(figsize=(6,4))
sns.histplot(df['g3'], kde=True)
plt.title("Final Grade Distribution")

plt.figure(figsize=(6,4))
sns.boxplot(x='studytime', y='g3', data=df)
plt.title("Study Time vs Final Grade")

plt.figure(figsize=(6,4))
sns.boxplot(x='failures', y='g3', data=df)
plt.title("Failures vs Final Grade")

plt.figure(figsize=(6,4))
sns.heatmap(df.corr(numeric_only=True), annot=True)
plt.title("Correlation Matrix")

plt.show()
