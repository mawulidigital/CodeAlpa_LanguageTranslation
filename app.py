import streamlit as st
from translator import translate_long_text, get_languages

st.title("Language Translator")

languages = get_languages()

source = st.selectbox("From:", languages, index=languages.index("english"))
target = st.selectbox("To:", languages, index=languages.index("french"))

user_text = st.text_area("Enter text to translate:")

if st.button("Translate"):
  try:
    result = translate_long_text(user_text, source, target)
    st.success("Translation complete:")
    st.code(result, language=None, wrap_lines=True)
  except ValueError as error:
    st.warning(str(error))
  except Exception:
    st.error("Something went wrong. Check your internet connection and try again.")