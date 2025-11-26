import streamlit as st

def run():
    st.title("📄 Importer votre CV")
    cv = st.file_uploader("Choisissez un fichier PDF", type=["pdf"])
    if cv:
        st.success("CV chargé avec succès !")
