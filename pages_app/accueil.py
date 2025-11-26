import streamlit as st
import os

def run():
    st.title("🤖 Plateforme career copilot")
    st.write("Bienvenue dans votre application, votre allié dans la recherche d'emploi.")

    # Chemin absolu vers l'image
    current_dir = os.path.dirname(__file__)
    image_path = os.path.join(current_dir, "../images.jpg")  # remonter d'un niveau

    if os.path.exists(image_path):
        st.image(image_path, use_container_width=True)
    else:
        st.error(f"L'image n'a pas été trouvée ici : {image_path}")
