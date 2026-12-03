import pandas as pd
import streamlit as st

import db
from ui import show_flash

st.title("Облік витрат")
show_flash()

categories = db.get_categories()
names = {name: cat_id for cat_id, name in categories}

col1, col2 = st.columns(2)
chosen = col1.selectbox("Категорія", ["Усі"] + list(names))
search = col2.text_input("Пошук за назвою")

rows = db.get_expenses(names.get(chosen), search.strip())
df = pd.DataFrame(
    rows, columns=["ID", "Назва", "Сума, грн", "Дата", "Категорія"]
)

total = float(df["Сума, грн"].sum())
average = total / len(df) if len(df) else 0.0
m1, m2, m3 = st.columns(3)
m1.metric("Загальна сума", f"{total:,.2f} грн".replace(",", " "))
m2.metric("Кількість витрат", len(df))
average_text = f"{average:,.2f} грн".replace(",", " ")
m3.metric("Середня витрата", average_text)

if df.empty:
    st.warning("Витрат за вашим запитом не знайдено.")
else:
    st.subheader("Список витрат")
    st.dataframe(df, hide_index=True)
    st.subheader("Витрати за категоріями")
    st.bar_chart(df.groupby("Категорія")["Сума, грн"].sum())
