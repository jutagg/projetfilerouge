import streamlit as st
from controllers.connexion import login
from models.delivery import get_deliveries

def show():

    st.title("Login")

    email = st.text_input("Email")
    password = st.text_input("Mot de passe", type="password")

    if st.button("Se connecter"):
        if login(email.strip(), password.strip()):
            st.session_state.logged_in = True
            st.session_state.username = email
            st.session_state.deliveries = get_deliveries()
            st.rerun()
        else:
            st.error("Incorrect")
