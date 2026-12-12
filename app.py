import streamlit as st
from translator import translate_long_text

st.title("Language Translator")

user_text = st.text_area("Enter text to translate: ")

if st.button("Translate"):
  try:
    result = translate_long_text(user_text, "english", "french")
    st.write(result)
  except ValueError as error:
    st.warning(str(error))
  except Exception:
    st.error("Somthing went wrong. Check your internent connection and try again.")