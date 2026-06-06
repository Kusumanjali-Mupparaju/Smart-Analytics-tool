import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Smart Analytics Tool", layout="wide")

st.title("Smart Analytics Tool")

file = st.file_uploader("Upload CSV File", type=["csv"])

if file is not None:

    df = pd.read_csv(file)

    df.columns = df.columns.str.strip()

    st.header("Dataset Preview")
    st.dataframe(df.head())

    st.header("Missing Values Analysis")
    missing = df.isnull().sum()
    st.write(missing)

    fig1 = px.bar(x=missing.index, y=missing.values, title="Missing Values")
    st.plotly_chart(fig1, use_container_width=True)

    st.header("Statistical Summary")
    st.write(df.describe())

    numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns

    st.header("Data Visualizations")

    if len(numeric_cols) > 0:

        st.subheader("Histogram")
        col1 = st.selectbox("Select column for histogram", numeric_cols)
        fig2 = px.histogram(df, x=col1)
        st.plotly_chart(fig2, use_container_width=True)

    if len(numeric_cols) >= 2:

        st.subheader("Scatter Plot")
        x_axis = st.selectbox("Select X axis", numeric_cols, index=0)
        y_axis = st.selectbox("Select Y axis", numeric_cols, index=1)

        fig3 = px.scatter(df, x=x_axis, y=y_axis)
        st.plotly_chart(fig3, use_container_width=True)

    if len(numeric_cols) > 0:

        st.subheader("Box Plot")
        box_col = st.selectbox("Select column for box plot", numeric_cols)

        fig4 = px.box(df, y=box_col)
        st.plotly_chart(fig4, use_container_width=True)

    st.success("Analysis Completed Successfully")