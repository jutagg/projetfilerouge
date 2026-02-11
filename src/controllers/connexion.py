import streamlit as st
from models.user import check_user

def login(email, password):
    return check_user(email, password)

def logout():
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.session_state.page = "login"
