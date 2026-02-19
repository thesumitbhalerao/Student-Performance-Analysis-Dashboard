import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns

# Load Data
df = pd.read_csv("students.csv")

df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(" ", "_")

df['average_grade'] = (df['g1'] + df['g2'] + df['g3']) / 3

# Dashboard Title
st.title("📊 Student Performance Analysis Dashboard")

st.markdown("---")

# Dataset Preview
st.subheader("📁 Dataset Preview")
st.dataframe(df.head())

st.markdown("---")

# Grade Distribution
st.subheader("📊 Final Grade Distribution")

fig, ax = plt.subplots()
sns.histplot(df['g3'], kde=True, ax=ax)
st.pyplot(fig)

st.markdown(
"""
**Observation:**  
Most students are clustered around average grade levels, indicating moderate variability in academic performance.
"""
)

st.markdown("---")

# Study Time
st.subheader("📚 Study Time vs Final Grade")

fig, ax = plt.subplots()
sns.boxplot(x='studytime', y='g3', data=df, ax=ax)
st.pyplot(fig)

st.markdown(
"""
**Observation:**  
Students who spend more time studying generally tend to achieve higher final grades.  
While not absolute for every individual, the overall pattern suggests a positive academic impact.
"""
)

st.markdown("---")

# Failures
st.subheader("⚠️ Failures vs Final Grade")

fig, ax = plt.subplots()
sns.boxplot(x='failures', y='g3', data=df, ax=ax)
st.pyplot(fig)

st.markdown(
"""
**Observation:**  
Students with previous academic failures typically show lower final grades.  
This highlights how repeated academic difficulties may influence future outcomes.
"""
)

st.markdown("---")

# Correlation Matrix
st.subheader("🔗 Correlation Matrix")

fig, ax = plt.subplots(figsize=(8,6))
sns.heatmap(df.corr(numeric_only=True), annot=True, ax=ax)
st.pyplot(fig)

st.markdown(
"""
**Observation:**  
Earlier grades (G1 and G2) exhibit the strongest relationship with the final grade (G3),  
suggesting that academic performance tends to follow a progressive pattern.
"""
)

st.markdown("---")

# Final Insight Summary
st.subheader("✅ Final Insight Summary")

st.markdown(
"""
Academic performance appears influenced by multiple interconnected factors.

• Consistent study habits contribute positively to outcomes  
• Previous failures negatively impact performance trends  
• Final grades reflect moderate variability across students  
• Early academic results strongly shape final achievement  

Overall, student success reflects a balance of academic consistency, study behavior, and prior performance.
"""
)
