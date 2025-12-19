"""
translate.py
--------------
Utility for language detection and translation
Supports English, Hindi, Marathi
"""

from googletrans import Translator

translator = Translator()

SUPPORTED_LANGUAGES = {
    "en": "English",
    "hi": "Hindi",
    "mr": "Marathi"
}

def detect_language(text: str) -> str:
    """
    Detect language of input text
    Returns language code: en / hi / mr
    """
    try:
        detected = translator.detect(text)
        return detected.lang
    except Exception:
        return "en"


def translate_text(text: str, target_lang: str = "en") -> str:
    """
    Translate text to target language
    """
    try:
        if not text.strip():
            return text

        translated = translator.translate(text, dest=target_lang)
        return translated.text
    except Exception:
        return text


def translate_if_needed(text: str, target_lang: str) -> str:
    """
    Detect language and translate only if required
    """
    source_lang = detect_language(text)

    if source_lang == target_lang:
        return text

    return translate_text(text, target_lang)


# ===============================
# LOCAL TESTING
# ===============================
if __name__ == "__main__":
    while True:
        msg = input("\nEnter text (exit to quit): ")
        if msg.lower() == "exit":
            break

        lang = detect_language(msg)
        print("Detected Language:", SUPPORTED_LANGUAGES.get(lang, lang))

        print("English:", translate_text(msg, "en"))
        print("Hindi  :", translate_text(msg, "hi"))
        print("Marathi:", translate_text(msg, "mr"))
