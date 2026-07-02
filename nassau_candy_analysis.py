import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Nassau Candy Distributor Analysis")

# Upload CSV
uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    st.subheader("Dataset Information")
    st.write(df.shape)

    st.subheader("Missing Values")
    st.write(df.isnull().sum())

    # Numeric columns
    numeric_cols = df.select_dtypes(include='number').columns

    if len(numeric_cols) > 0:
        col = st.selectbox("Select a column for visualization", numeric_cols)

        fig, ax = plt.subplots()
        df[col].hist(ax=ax)
        ax.set_title(col)

        st.pyplot(fig)