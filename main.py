import sys
import os
import streamlit as st

sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from controllers.connexion import login
from views.home import show as show_home
from models.delivery import get_deliveries

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""
if "page" not in st.session_state:
    st.session_state.page = "login"
if "deliveries" not in st.session_state:
    st.session_state.deliveries = None

if st.session_state.page == "login":
    st.title("Login")
    with st.form("login_form"):
        email = st.text_input("Email")
        password = st.text_input("Mot de passe", type="password")
        submit = st.form_submit_button("Se connecter")
        if submit:
            if login(email.strip(), password.strip()):
                st.session_state.logged_in = True
                st.session_state.username = email.strip()
                st.session_state.deliveries = get_deliveries() 
                st.session_state.page = "home"
                st.stop()
            else:
                st.error("Email ou mot de passe incorrect")

elif st.session_state.page == "home":
    show_home()
