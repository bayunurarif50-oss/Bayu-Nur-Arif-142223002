
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Teen Mental Health Dashboard", layout="wide")

st.title("📊 Teen Mental Health Dashboard")

uploaded_file = st.file_uploader("Upload CSV Dataset", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    try:
        df = pd.read_csv("Teen_Mental_Health_Dataset_2.csv")
        st.info("Menggunakan dataset bawaan.")
    except:
        st.warning("Upload file CSV terlebih dahulu.")
        st.stop()

st.subheader("Preview Data")
st.dataframe(df.head())

st.metric("Jumlah Data", len(df))

col1, col2 = st.columns(2)

with col1:
    fig = px.histogram(df, x="age", title="Distribusi Umur")
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig = px.histogram(df, x="gender", title="Distribusi Gender")
    st.plotly_chart(fig, use_container_width=True)

numeric_cols = df.select_dtypes(include="number").columns.tolist()

st.subheader("Korelasi")
fig = px.imshow(df[numeric_cols].corr(), text_auto=True)
st.plotly_chart(fig, use_container_width=True)

st.subheader("Analisis Depresi")
if "depression_label" in df.columns:
    fig = px.pie(
        df,
        names="depression_label",
        title="Proporsi Depression Label"
    )
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Filter Data")
selected_age = st.slider(
    "Pilih Rentang Umur",
    int(df["age"].min()),
    int(df["age"].max()),
    (int(df["age"].min()), int(df["age"].max()))
)

filtered = df[(df["age"] >= selected_age[0]) & (df["age"] <= selected_age[1])]

st.write("Jumlah Data Setelah Filter:", len(filtered))
st.dataframe(filtered)

st.download_button(
    "Download Filtered Data",
    filtered.to_csv(index=False),
    "filtered_data.csv",
    "text/csv"
)
