import pandas as pd
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Load metadata.csv (adjust the path if needed)
df = pd.read_csv("data/metadata.csv", low_memory=False)
print(df.head())   # Preview first 5 rows
# Dimensions
print("Shape (rows, cols):", df.shape)

# Data types + non-null counts
print(df.info())

# Missing values
print(df.isnull().sum().head(10))

# Statistics for numeric columns
print(df.describe())
# Drop rows with missing critical info
df = df.dropna(subset=["title", "publish_time"])

# Fill missing abstracts with empty string
df["abstract"] = df["abstract"].fillna("")
# Convert publish_time to datetime
df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")

# Extract year
df["year"] = df["publish_time"].dt.year

# Add abstract word count
df["abstract_word_count"] = df["abstract"].apply(lambda x: len(x.split()))
year_counts = df["year"].value_counts().sort_index()
print(year_counts)
top_journals = df["journal"].value_counts().head(10)
print(top_journals)
from collections import Counter
import re

titles = " ".join(df["title"].dropna()).lower()
words = re.findall(r"\b[a-z]{3,}\b", titles)  # only words with 3+ letters
word_freq = Counter(words).most_common(20)
print(word_freq)

# Publications by year
year_counts.plot(kind="bar", figsize=(8,5), title="Publications by Year")
plt.show()

# Top journals
top_journals.plot(kind="barh", figsize=(8,5), title="Top Publishing Journals")
plt.show()

# Load data
df = pd.read_csv("data/metadata.csv", low_memory=False)
df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
df["year"] = df["publish_time"].dt.year

st.title("CORD-19 Data Explorer")
st.write("Interactive exploration of COVID-19 research papers")

# Year range filter
year_range = st.slider("Select year range", int(df["year"].min()), int(df["year"].max()), (2020, 2021))
filtered = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])]

# Show preview
st.dataframe(filtered.head())

# Publications by year chart
year_counts = filtered["year"].value_counts().sort_index()
fig, ax = plt.subplots()
year_counts.plot(kind="bar", ax=ax)
st.pyplot(fig)
