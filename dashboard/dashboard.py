
# import streamlit
import streamlit as st

# import pandas
import pandas as pd

# code for streamlit dashboard
st.title("Sales Dashboard")

@st.cache_data
# read data/sales.csv
def load_data():
    df = pd.read_csv("data/sales.csv", parse_dates=["date"])
    return df

# call load_data function
df = load_data()

# create sidebar with header
st.sidebar.header("Filter Options")

# 1. Side bar selector setup for region
region = st.sidebar.selectbox(
    "Select Region",
    options=["All"] + sorted(df["region"].unique().tolist())
)
# 1.1 Logic for region selector
if region != "All":
    df = df[df["region"] == region]

# 2. Side bar selector setup for region
product = st.sidebar.selectbox(
    "Select Product",
    options=["All"] + sorted(df["product"].unique().tolist())
)

# 2.1 Logic for product selector
if product != "All":
    df = df[df["product"] == product]

# 3. KPI for units and revenue
st.subheader("Summary Metrics")
st.metric("Total Units Sold", int(df["units_sold"].sum()))
st.metric("Total Revenue", f"${df['revenue'].sum():,.2f}")

# 4. Revenue trend - line chart
st.subheader("Revenue Over Time")
revenue_over_time = df.groupby("date")["revenue"].sum().reset_index()
st.line_chart(
    revenue_over_time.rename(columns={"date": "index"}).set_index("index")
)

# 5. cast subheader as title
st.subheader("Filtered Sales Data")
# 6. cast df loaded to st dataframe
st.dataframe(df)
