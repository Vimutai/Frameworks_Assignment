# app.py

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud, STOPWORDS

# -----------------------------
# Page config
# -----------------------------
st.set_page_config(
    page_title="CORD-19 Data Explorer",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# Load data
# -----------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("data/metadata.csv", low_memory=False)
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df['year'] = df['publish_time'].dt.year
    return df

df = load_data()

# -----------------------------
# Sidebar filters
# -----------------------------
st.sidebar.header("Filters")

year_range = st.sidebar.slider(
    "Select publication year range",
    int(df['year'].min()),
    int(df['year'].max()),
    (2020, 2022)
)

top_journals = df['journal'].value_counts().head(10).index.tolist()
selected_journals = st.sidebar.multiselect(
    "Select journals (optional)",
    options=top_journals,
    default=top_journals
)

# Filter dataframe based on sidebar
filtered_df = df[
    (df['year'] >= year_range[0]) & 
    (df['year'] <= year_range[1]) &
    (df['journal'].isin(selected_journals))
]

# -----------------------------
# App title
# -----------------------------
st.title("🦠 CORD-19 Data Explorer")
st.write("Interactive exploration of COVID-19 research papers")

# -----------------------------
# Tabs for organization
# -----------------------------
tab1, tab2, tab3, tab4 = st.tabs(["Overview", "Charts", "Word Cloud", "Data Sample"])

# -----------------------------
# Tab 1: Overview
# -----------------------------
with tab1:
    st.header("Overview")
    st.write(f"Total papers in selection: **{filtered_df.shape[0]}**")
    st.write(f"Year range: **{year_range[0]} - {year_range[1]}**")
    st.write(f"Journals selected: **{len(selected_journals)}**")

# -----------------------------
# Tab 2: Charts
# -----------------------------
with tab2:
    st.header("Charts")

    # Publications by Year
    year_counts = filtered_df['year'].value_counts().sort_index()
    fig1, ax1 = plt.subplots()
    sns.barplot(x=year_counts.index, y=year_counts.values, palette="Blues_d", ax=ax1)
    ax1.set_xlabel("Publication Year")
    ax1.set_ylabel("Number of Papers")
    ax1.set_xticklabels(ax1.get_xticklabels(), rotation=45)
    st.subheader("Publications by Year")
    st.pyplot(fig1)

    # Top Journals
    journal_counts = filtered_df['journal'].value_counts().head(10)
    fig2, ax2 = plt.subplots()
    sns.barplot(y=journal_counts.index, x=journal_counts.values, palette="Greens_d", ax=ax2)
    ax2.set_xlabel("Number of Papers")
    ax2.set_ylabel("Journal")
    st.subheader("Top Journals")
    st.pyplot(fig2)

    # Source distribution
    source_counts = filtered_df['source_x'].value_counts()
    fig3, ax3 = plt.subplots()
    sns.barplot(y=source_counts.index, x=source_counts.values, palette="Oranges_d", ax=ax3)
    ax3.set_xlabel("Number of Papers")
    ax3.set_ylabel("Source")
    st.subheader("Papers by Source")
    st.pyplot(fig3)

# -----------------------------
# Tab 3: Word Cloud
# -----------------------------
with tab3:
    st.header("Word Cloud of Titles")
    # Sample 10,000 titles to avoid memory issues
    titles_text = " ".join(filtered_df["title"].dropna().astype(str).sample(10000, random_state=42))
    stopwords = set(STOPWORDS)
    wordcloud = WordCloud(
        width=800, height=400,
        background_color="white",
        stopwords=stopwords
    ).generate(titles_text)
    fig_wc, ax_wc = plt.subplots(figsize=(15, 7))
    ax_wc.imshow(wordcloud, interpolation='bilinear')
    ax_wc.axis("off")
    st.pyplot(fig_wc)

# -----------------------------
# Tab 4: Data Sample
# -----------------------------
with tab4:
    st.header("Sample of Data")
    st.dataframe(filtered_df.sample(10))
