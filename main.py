import streamlit as st
from streamlit_option_menu import option_menu

# import des pages
from pages_app import accueil, uploader_cv, simulateur_entretien, automatisation

st.set_page_config(page_title="Auto-Candidature", page_icon="🤖", layout="wide")

# ---- Custom CSS ----
st.markdown("""
<style>
body {
    background-color: #F4F6F9;
}
</style>
""", unsafe_allow_html=True)

# ---- Sidebar ----
with st.sidebar:
    st.image("logo.png")
    selected = option_menu(
        "Menu",
        ["🏠 Accueil", "📄 Uploader CV", "🎤 Simulateur d'entretien", "⚙️ Automatisation"],
        icons=["house", "filetype-pdf", "mic", "robot"],
    )

# ---- Appel de la page correspondante ----
if selected == "🏠 Accueil":
    accueil.run()
elif selected == "📄 Uploader CV":
    uploader_cv.run()
elif selected == "🎤 Simulateur d'entretien":
    simulateur_entretien.run()
elif selected == "⚙️ Automatisation":
    automatisation.run()
