import streamlit as st


def flash(kind, text):
    st.session_state["flash"] = (kind, text)


def show_flash():
    message = st.session_state.pop("flash", None)
    if message:
        kind, text = message
        getattr(st, kind)(text)
