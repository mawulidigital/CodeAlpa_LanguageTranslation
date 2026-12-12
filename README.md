# Language Translation Tool

A web app that translates text between 300+ languages and can read the translation aloud. Built with Python and Streamlit as part of the CodeAlpha Artificial Intelligence internship (Task 1).

## Features

- Choose the source and target language from dropdown menus
- Translates text of any length (long text is split into chunks automatically)
- Copy button for the translated text
- Text-to-speech: listen to the translation (for supported languages)
- Friendly error messages for empty input or connection problems

## Tech Stack

- **Python 3.12**
- **Streamlit**: the web interface
- **deep-translator** (MyMemory API): the translation
- **gTTS**: text-to-speech

## How It Works

The project is split into two files:

- `translator.py`: the logic (splitting text, calling the translation API, looking up voice codes, generating audio)
- `app.py`: the Streamlit interface that calls the functions in `translator.py`

MyMemory accepts at most 500 characters per request, so long text is split into sentence-based chunks, translated one by one, and joined back together.

## How to Run

1. Clone the repository:
   ```
   git clone https://github.com/mawulididtal/CodeAlpha_LanguageTranslationTool.git
   cd CodeAlpha_LanguageTranslationTool
   ```
2. Create and activate a virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install the dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Start the app:
   ```
   streamlit run app.py
   ```

An internet connection is required.

## Limitations

- The free MyMemory API has a daily usage limit for anonymous users.
- Some languages have no text-to-speech voice.

## What I Learned

- Calling a translation API from Python
- Splitting text to respect API limits
- Error handling with `try` / `except`
- Building a web UI with Streamlit and keeping data between re-runs with `session_state`

## Author

**YOUR NAME**: CodeAlpha AI Intern
