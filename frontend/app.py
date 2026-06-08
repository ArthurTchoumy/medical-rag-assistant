import streamlit as st
import requests

st.title("Medical RAG Assistant")

question = st.text_input(
    "Posez une question médicale"
)

if st.button("Envoyer"):
    st.write("Question :", question)

    response = requests.get(
        "http://backend:8000/health"
    )

    st.json(response.json())