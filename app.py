import streamlit as st
from translator import translate_long_text, get_languages, get_tts_code, text_to_speech

st.title("Language Translator")

languages = get_languages()

# Memory box: created only the first time
if "result" not in st.session_state:
    st.session_state.result = ""
    st.session_state.result_language = ""
    st.session_state.audio = None

source = st.selectbox("From:", languages, index=languages.index("english"))
target = st.selectbox("To:", languages, index=languages.index("french"))

user_text = st.text_area("Enter text to translate:")

if st.button("Translate"):
    try:
        st.session_state.result = translate_long_text(user_text, source, target)
        st.session_state.result_language = target
        st.session_state.audio = None
    except ValueError as error:
        st.warning(str(error))
    except Exception:
        st.error("Something went wrong. Check your internet connection and try again.")

# Display section: reads from memory, so it shows on every re-run
if st.session_state.result:
  st.success("Translation complete:")
  st.code(st.session_state.result, language=None, wrap_lines=True)

  voice_code = get_tts_code(st.session_state.result_language)
  if voice_code is None:
      st.info("No voice is available for this language.")
  else:
    if st.button("Speak"):
      try:
        st.session_state.audio = text_to_speech(st.session_state.result, voice_code)
      except Exception:
        st.error("Could not generate audio. Try again.")
    if st.session_state.audio:
      st.audio(st.session_state.audio, format="audio/mp3")