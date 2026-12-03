import streamlit as st

import db

st.set_page_config(page_title="Облік витрат", page_icon="💰")

db.init_db()

pages = [
    st.Page(
        "views/overview.py",
        title="Витрати та статистика",
        default=True,
    ),
    st.Page("views/manage.py", title="Керування даними"),
    st.Page("views/about.py", title="Про автора"),
]
st.navigation(pages).run()
