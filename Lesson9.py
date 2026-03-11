import streamlit as st
import pandas as pd

df = pd.read_csv("data.csv")

df = df.rename(columns={
    "Quận/Huyện": "district",
    "Giá bán/m2": "price",
    "Loại hình nhà ở": "type"
})

df_over_100 = df[df["price"] > 100]

st.write("### Danh sách nhà có giá > 100 triệu/m²")
st.dataframe(df_over_100)