import streamlit as st
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

def perform_eda(df: pd.DataFrame):
    st.subheader("Dataset Overview")
    st.write(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

    st.markdown("**Data types**")
    st.dataframe(df.dtypes.astype(str))

    st.markdown("**Missing values**")
    miss = df.isna().sum()
    st.dataframe(miss[miss > 0].sort_values(ascending=False))

    st.markdown("**Categorical summary (top values)**")
    cat_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
    for c in cat_cols:
        vals = df[c].dropna().value_counts().head(6)
        st.write(f"- {c}:")
        st.write(vals)

    st.markdown("---")
    st.subheader("Numeric Summary")
    num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    if not num_cols:
        st.info("No numeric columns available for numeric summaries / correlation.")
        return

    st.dataframe(df[num_cols].describe().T)

    st.markdown("**Outlier detection (boxplot)**")
    fig, ax = plt.subplots(figsize=(12, 6))
    sns.boxplot(data=df[num_cols], ax=ax)
    st.pyplot(fig)

    st.markdown("**Correlation Matrix**")
    if len(num_cols) < 2:
        st.info("Need at least two numeric columns to compute correlation.")
    else:
        try:
            corr = df[num_cols].corr()
            fig, ax = plt.subplots(figsize=(8, 6))
            sns.heatmap(corr, annot=True, fmt=".2f", cmap="vlag", ax=ax, center=0)
            st.pyplot(fig)
        except Exception as e:
            st.error(f"Could not compute or render correlation matrix: {e}")

    st.success("✅ EDA complete!")
