import streamlit as st
import pandas as pd
from send_email import send_email

st.header("Contact Us")

df = pd.read_csv("topics.csv")



with st.form(key="email_forms"):
    user_email = st.text_input("Input your email address")
    topics = df["topic"].tolist() # převedení csv do listu
    topic = st.selectbox("What topic do you want to discuss",topics) # select box čerpající z listu
    message = st.text_area("Your message")
    raw_message = message + "\n" + user_email
    message = f"""\
Subject: New email from {user_email}

From: {user_email}
Topic: {topic}
{raw_message}
"""
    
    button = st.form_submit_button("Submit")
    if button:
        send_email(message)
        st.info("Your mail was send succesfully")