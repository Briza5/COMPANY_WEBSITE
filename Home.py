import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")

st.header("My project company")

st.write("This website was developed as part of a project for a Python course on Udemy.")

st.subheader("Our Team")

col1, empty_col, col2, empty_col, col3 = st.columns([2.5,0.5,2.5,0.5,2.5])

df = pd.read_csv("data.csv")

with col1:
    for index, row in df[:4].iterrows():
        first_name = str(row["first name"]).title()
        last_name = str(row["last name"]).title()
        full_name = f"{first_name} {last_name}"
        st.subheader(full_name)
        st.write(row["role"])
        st.image("images/" + row["image"])

with col2:
    for index, row in df[4:8].iterrows():
        first_name = str(row["first name"]).title()
        last_name = str(row["last name"]).title()
        full_name = f"{first_name} {last_name}"
        st.subheader(full_name)
        st.write(row["role"])
        st.image("images/" + row["image"])

with col3:
    for index, row in df[8:].iterrows():
        first_name = str(row["first name"]).title()
        last_name = str(row["last name"]).title()
        full_name = f"{first_name} {last_name}"
        st.subheader(full_name)
        st.write(row["role"])
        st.image("images/" + row["image"])

