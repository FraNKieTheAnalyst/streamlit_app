import streamlit as st

def run():
    st.title("🎤 Simulateur interactif d'entretien")
    question = st.text_input("Posez votre question")
    if question:
        st.write("🤖 Réponse du bot : ...")
