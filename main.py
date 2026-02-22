import sys
import os
import streamlit as st

sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from views.login import show as show_login
from views.home import show as show_home
from views.livreur import show as show_livreur
from views.analysis import show as show_analysis
from controllers.connexion import logout

st.set_page_config(layout="wide")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    show_login()

else:
    if st.sidebar.button("Log out"):
        logout()
        st.session_state.logged_in = False
        st.rerun()

    page = st.sidebar.radio(
        "Menu",
        ["Data global", "Livreurs", "Analyse"]
    )


    if page == "Data global":
        show_home()

    elif page == "Livreurs":
        show_livreur()

    elif page == "Analyse":
        show_analysis()
