# auth.py

import streamlit as st
from config import CREDENTIALS

def login(username, password):
    """Memeriksa apakah username dan password cocok dengan data credentials"""
    return username in CREDENTIALS and CREDENTIALS[username] == password

def logout():
    """Menghapus status login dari session state"""
    st.session_state['logged_in'] = False
    st.session_state['username'] = ""