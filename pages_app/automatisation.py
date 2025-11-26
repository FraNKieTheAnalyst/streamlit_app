import streamlit as st

def run():
    st.title("⚙️ Lancer l'automatisation")
    platform = st.selectbox("Plateforme :", ["LinkedIn", "Indeed", "Hellowork", "welcome to the jungle"])
    job_title = st.text_input("Poste recherché")
    location = st.text_input("Ville")

    if st.button("🚀 Lancer"):
        st.success("Automatisation lancée !")
