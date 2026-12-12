import re
from deep_translator import MyMemoryTranslator


def split_long_sentence(sentence, max_length):
  pieces = []
  for start in range(0, len(sentence), max_length):
    pieces.append(sentence[start:start + max_length])
  return pieces


def split_text(text, max_length=450):
  sentences = re.split(r"(?<=[.!?])\s+", text)

  safe_sentences = []
  for sentence in sentences:
    if len(sentence) > max_length:
      safe_sentences.extend(split_long_sentence(sentence, max_length))
    else:
      safe_sentences.append(sentence)

  chunks = []
  current = ""
  for sentence in safe_sentences:
    if len(current) + len(sentence) + 1 <= max_length:
     current = current + " " + sentence
    else:
      if current.strip():
        chunks.append(current.strip())
      current = sentence
  if current.strip():
    chunks.append(current.strip())
  return chunks


def translate_with_mymemory(text, source, target):
  text = text.strip()
  if text == "":
    raise ValueError("Please enter some text to translate.")

  translator = MyMemoryTranslator(source=source, target=target)
  return translator.translate(text)


def translate_long_text(text, source, target):
  text = text.strip()
  if text == "":
    raise ValueError("Please enter some text to translate.")

  translated_chunks = []
  for chunk in split_text(text):
    translated_chunks.append(translate_with_mymemory(chunk, source, target))
  return " ".join(translated_chunks)


def get_languages():
    translator = MyMemoryTranslator(source="english", target="french")
    languages = translator.get_supported_languages(as_dict=True)
    return sorted(languages.keys())

# This part only runs when you type: python translator.py
if __name__ == "__main__":
  print(translate_long_text("Good morning. How are you today?", "english", "french"))