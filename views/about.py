from pathlib import Path

import streamlit as st

AUTHOR = "Гримаковський Ім’я По батькові"
GROUP = "група"
SUBJECT = "Інформаційні технології (ЛР №6)"
PHOTO = Path(__file__).parent.parent / "assets" / "photo.png"

st.title("Про проєкт і автора")
st.write(
    "«Облік витрат» – вебзастосунок для обліку особистих витрат "
    "з фільтрацією, статистикою та збереженням даних у базі SQLite."
)

st.subheader("Структура бази даних")
st.markdown(
    "- **categories** (id, name) – довідник категорій витрат;\n"
    "- **expenses** (id, title, amount, spent_on, category_id) – "
    "витрати зі зв’язком FOREIGN KEY на таблицю categories."
)

st.subheader("Інформація про автора")
col1, col2 = st.columns([1, 2])
if PHOTO.exists():
    col1.image(str(PHOTO), caption="Розробник", width=200)
col2.write(f"Розробник: {AUTHOR}")
col2.write(f"Студент: {GROUP}")
col2.write(f"Дисципліна: {SUBJECT}")
