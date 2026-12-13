
import streamlit as st

st.title("Send Me a Message")

message = st.text_area("Write your message")

if st.button("Send"):
    if message:
        print("NEW MESSAGE:", message)
        st.success("Message sent!")
