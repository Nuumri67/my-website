import streamlit as st

st.title("My Website")

tab1, tab2, tab3 = st.tabs(["Home", "About", "Contact"])

with tab1:
    st.header("Home Page")
    st.write("Welcome to my website!")

with tab2:
    st.header("About Me")
    st.write("My name is Irmuun.")

with tab3:
    st.header("Contact")
    st.write("Contact me here.")