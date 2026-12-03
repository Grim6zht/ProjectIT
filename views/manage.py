from datetime import date

import streamlit as st

import db
from ui import flash, show_flash


def expense_form(names):
    with st.form("add_expense", clear_on_submit=True):
        title = st.text_input("Назва витрати")
        amount = st.number_input(
            "Сума, грн", min_value=0.0, value=100.0, step=10.0
        )
        spent_on = st.date_input("Дата", value=date.today())
        category = st.selectbox("Категорія", list(names))
        submitted = st.form_submit_button("Додати витрату")
    if not submitted:
        return
    if not title.strip():
        st.error("Назва не може бути порожньою.")
    elif amount <= 0:
        st.error("Сума має бути більшою за 0.")
    else:
        db.add_expense(
            title.strip(),
            amount,
            spent_on.isoformat(),
            names[category],
        )
        flash("success", "Витрату додано.")
        st.rerun()


def category_form():
    with st.form("add_category", clear_on_submit=True):
        name = st.text_input("Назва категорії")
        submitted = st.form_submit_button("Додати категорію")
    if not submitted:
        return
    if name.strip() and db.add_category(name.strip()):
        flash("success", "Категорію додано.")
        st.rerun()
    else:
        st.error("Назва порожня або така категорія вже існує.")


def edit_section():
    expenses = db.get_expenses()
    if not expenses:
        st.info("Витрат ще немає.")
        return
    options = {
        f"{row[0]} | {row[1]} ({row[2]:.2f} грн)": row[0]
        for row in expenses
    }
    label = st.selectbox("Оберіть витрату", list(options))
    new_amount = st.number_input(
        "Нова сума, грн", min_value=0.01, value=100.0, step=10.0
    )
    col1, col2 = st.columns(2)
    if col1.button("Оновити суму"):
        db.update_expense_amount(options[label], new_amount)
        flash("success", "Суму оновлено.")
        st.rerun()
    if col2.button("Видалити витрату"):
        db.delete_expense(options[label])
        flash("success", "Витрату видалено.")
        st.rerun()


def delete_category_section(names):
    chosen = st.selectbox("Категорія для видалення", list(names))
    if st.button("Видалити категорію"):
        result = db.delete_category(names[chosen])
        if result == "in_use":
            st.error("Категорію не можна видалити: є витрати.")
        else:
            flash("success", "Категорію видалено.")
            st.rerun()


st.title("Керування даними")
show_flash()

names = {name: cat_id for cat_id, name in db.get_categories()}

st.subheader("Додати витрату")
if names:
    expense_form(names)
else:
    st.warning("Спочатку додайте хоча б одну категорію.")

st.subheader("Додати категорію")
category_form()

st.subheader("Оновити або видалити витрату")
edit_section()

st.subheader("Видалити категорію")
if names:
    delete_category_section(names)
else:
    st.info("Категорій ще немає.")
