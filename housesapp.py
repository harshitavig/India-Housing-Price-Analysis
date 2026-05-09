import streamlit as st
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# ============================================
# PAGE CONFIG
# ============================================

st.set_page_config(
    page_title="India Housing Price Analysis Dashboard",
    layout="wide"
)

# ============================================
# TITLE
# ============================================

st.title("🏠 India Housing Price Analysis Dashboard")

st.markdown(
    "Interactive dashboard for analyzing property prices, sizes, amenities, and investment trends across India."
)

# ============================================
# LOAD DATA
# ============================================
file_id ="1rZTCn75q6GleAPaz0GkRFGCCwO_IsOVp"
url = f"https://drive.google.com/uc?id={file_id}"

df = pd.read_csv(url)

# Sample Data for Scatterplots
sample_df = df.sample(5000, random_state=42)

# SIDEBAR FILTERS / SLICERS

st.sidebar.header("🎛 Dashboard Filters")
# CITY FILTER

selected_city = st.sidebar.selectbox(
    "Select City",
    ["All"] + list(df['City'].unique())
)

# PROPERTY TYPE FILTER

selected_property = st.sidebar.selectbox(
    "Select Property Type",
    ["All"] + list(df['Property_Type'].unique())
)

# FURNISHED STATUS FILTER

selected_furnished = st.sidebar.selectbox(
    "Furnished Status",
    ["All"] + list(df['Furnished_Status'].unique())
)

# BHK FILTER

selected_bhk = st.sidebar.slider(
    "Select BHK",
    int(df['BHK'].min()),
    int(df['BHK'].max()),
    (
        int(df['BHK'].min()),
        int(df['BHK'].max())
    )
)

#PRICE RANGE FILTER

selected_price = st.sidebar.slider(
    "Select Price Range (Lakhs)",
    int(df['Price_in_Lakhs'].min()),
    int(df['Price_in_Lakhs'].max()),
    (
        int(df['Price_in_Lakhs'].min()),
        int(df['Price_in_Lakhs'].max())
    )
)

# AVAILABILITY STATUS FILTER

selected_availability = st.sidebar.selectbox(
    "Availability Status",
    ["All"] + list(df['Availability_Status'].unique())
)

# TRANSPORT ACCESSIBILITY FILTER

selected_transport = st.sidebar.selectbox(
    "Transport Accessibility",
    ["All"] + list(df['Public_Transport_Accessibility'].unique())
)
 
# ============================================
# APPLY FILTERS
# ============================================

filtered_df = df.copy()

# City Filter

if selected_city != "All":
    filtered_df = filtered_df[
        filtered_df['City'] == selected_city
    ]

# Property Type Filter

if selected_property != "All":
    filtered_df = filtered_df[
        filtered_df['Property_Type'] == selected_property
    ]

# Furnished Status Filter

if selected_furnished != "All":
    filtered_df = filtered_df[
        filtered_df['Furnished_Status'] == selected_furnished
    ]

# Availability Status Filter

if selected_availability != "All":
    filtered_df = filtered_df[
        filtered_df['Availability_Status'] == selected_availability
    ]

# Transport Accessibility Filter    
if selected_transport != "All":
    filtered_df = filtered_df[
        filtered_df['Public_Transport_Accessibility'] == selected_transport
    ]   

# BHK Filter
filtered_df = filtered_df[
    (filtered_df['BHK'] >= selected_bhk[0]) &
    (filtered_df['BHK'] <= selected_bhk[1])
]

# Price Range Filter
filtered_df = filtered_df[
    (filtered_df['Price_in_Lakhs'] >= selected_price[0]) &
    (filtered_df['Price_in_Lakhs'] <= selected_price[1])
]

# ============================================
# KPI SECTION
# ============================================

st.subheader("📌 Key Metrics")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Properties",
        filtered_df.shape[0]
    )

with col2:
    st.metric(
        "Average Price (Lakhs)",
        round(filtered_df['Price_in_Lakhs'].mean(), 2)
    )

with col3:
    st.metric(
        "Average Size (SqFt)",
        round(filtered_df['Size_in_SqFt'].mean(), 2)
    )

with col4:
    st.metric(
        "Avg Price per SqFt",
        round(filtered_df['Price_per_SqFt'].mean(), 2)
    )

# ============================================
# DATA PREVIEW
# ============================================

st.subheader("📄 Dataset Preview")

st.dataframe(filtered_df.head())

# ============================================
# PRICE DISTRIBUTION
# ============================================

st.subheader("📊 Distribution of Property Prices")

fig, ax = plt.subplots(figsize=(8,5))

sns.histplot(
    filtered_df['Price_in_Lakhs'],
    bins=30,
    ax=ax
)

ax.set_title("Property Price Distribution")

st.pyplot(fig)

# ============================================
# SIZE DISTRIBUTION
# ============================================

st.subheader("📏 Distribution of Property Sizes")

fig, ax = plt.subplots(figsize=(8,5))

sns.histplot(
    filtered_df['Size_in_SqFt'],
    bins=30,
    ax=ax
)

ax.set_title("Property Size Distribution")

st.pyplot(fig)

# ============================================
# SIZE VS PRICE
# ============================================

st.subheader("📈 Property Size vs Price")

fig, ax = plt.subplots(figsize=(8,5))

sns.scatterplot(
    x='Size_in_SqFt',
    y='Price_in_Lakhs',
    data=sample_df,
    ax=ax
)

ax.set_title("Size vs Price")

st.pyplot(fig)

# ============================================
# BHK VS PRICE
# ============================================

st.subheader("🏢 BHK vs Property Price")

fig, ax = plt.subplots(figsize=(8,5))

sns.boxplot(
    x='BHK',
    y='Price_in_Lakhs',
    data=filtered_df,
    ax=ax
)

ax.set_title("BHK vs Price")

st.pyplot(fig)

# ============================================
# PROPERTY TYPE VS PRICE PER SQFT
# ============================================

st.subheader("🏠 Property Type vs Price per SqFt")

fig, ax = plt.subplots(figsize=(8,5))

sns.boxplot(
    x='Property_Type',
    y='Price_per_SqFt',
    data=filtered_df,
    ax=ax
)

ax.set_title("Property Type vs Price per SqFt")

st.pyplot(fig)

# ============================================
# FURNISHED STATUS VS PRICE
# ============================================

st.subheader("🛋 Furnished Status vs Price")

fig, ax = plt.subplots(figsize=(8,5))

sns.boxplot(
    x='Furnished_Status',
    y='Price_in_Lakhs',
    data=filtered_df,
    ax=ax
)

ax.set_title("Furnished Status vs Price")

st.pyplot(fig)

# ============================================
# CITY-WISE AVERAGE PRICE
# ============================================

st.subheader("🌆 Average Property Price by City")

city_price = (
    filtered_df.groupby('City')['Price_in_Lakhs']
    .mean()
    .sort_values(ascending=False)
)

fig, ax = plt.subplots(figsize=(12,5))

sns.barplot(
    x=city_price.index,
    y=city_price.values,
    ax=ax
)

plt.xticks(rotation=90)

ax.set_title("Average Property Price by City")

st.pyplot(fig)

# ============================================
# TRANSPORT ACCESSIBILITY
# ============================================

st.subheader("🚇 Public Transport Accessibility vs Price")

fig, ax = plt.subplots(figsize=(8,5))

sns.boxplot(
    x='Public_Transport_Accessibility',
    y='Price_per_SqFt',
    data=filtered_df,
    ax=ax
)

ax.set_title("Transport Accessibility vs Price per SqFt")

st.pyplot(fig)

# ============================================
# AMENITIES ANALYSIS
# ============================================

st.subheader("🏊 Amenities vs Price per SqFt")

# Create Amenities Count Feature
filtered_df['Amenities_Count'] = (
    filtered_df['Amenities']
    .apply(lambda x: len(str(x).split(',')))
)

fig, ax = plt.subplots(figsize=(8,5))

sns.scatterplot(
    x='Amenities_Count',
    y='Price_per_SqFt',
    data=filtered_df.sample(5000),
    ax=ax
)

ax.set_title("Amenities vs Price per SqFt")

st.pyplot(fig)

# ============================================
# CORRELATION HEATMAP
# ============================================

st.subheader("🔥 Correlation Heatmap")

numeric_df = filtered_df.select_dtypes(
    include=['int64', 'float64']
)

fig, ax = plt.subplots(figsize=(12,8))

sns.heatmap(
    numeric_df.corr(),
    annot=True,
    cmap='coolwarm',
    ax=ax
)

ax.set_title("Correlation Heatmap")

st.pyplot(fig)

# ============================================
# KEY INSIGHTS
# ============================================

st.subheader("🧠 Key Insights")

st.markdown("""
- Property prices vary significantly across cities and property types.
- Furnished properties generally have higher prices.
- Better public transport accessibility improves investment potential.
- More amenities are associated with higher price per square foot.
- Larger BHK properties usually have higher overall prices.
""")