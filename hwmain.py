import speech_recognition as sr
import pyttsx3
from googletrans import Translator
from colorama import init, Fore, Style

init(autoreset=True)

def speak(text, language="en"):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    voices = engine.getProperty('voices')
    if language == "en":
        engine.setProperty('voice', voices[0].id)
    else:
        if len(voices) > 1:
            engine.setProperty('voice', voices[1].id)
        else:
            engine.setProperty('voice', voices[0].id)
    engine.say(text)
    engine.runAndWait()

def speech_to_text():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print(Fore.CYAN + "🎤 Please speak now in " + Fore.YELLOW + "English" + Fore.CYAN + "...")
        audio = recognizer.listen(source)
    try:
        print(Fore.MAGENTA + "🔎 Recognizing...")
        text = recognizer.recognize_google(audio, language="en-US")
        print(Fore.GREEN + f"✅ Recognized: {text}")
        return text
    except sr.UnknownValueError:
        print(Fore.RED + "❌ Sorry, I did not understand that.")
        return None
    except sr.RequestError as e:
        print(Fore.RED + f"⚠️ API Error: {e}")
        return ""

def translate_text(text, target_language="es"):
    translator = Translator()
    translation = translator.translate(text, dest=target_language)
    print(Fore.BLUE + f"🌍 Translated: " + Fore.YELLOW + f"{translation.text}")
    return translation.text

def display_language_options():
    print(Fore.LIGHTYELLOW_EX + Style.BRIGHT + "\n🌐 Available Languages:")
    print(Fore.LIGHTGREEN_EX + "1. Hindi (hi)")
    print(Fore.LIGHTGREEN_EX + "2. Tamil (ta)")
    print(Fore.LIGHTGREEN_EX + "3. Telugu (te)")
    print(Fore.LIGHTGREEN_EX + "4. Bengali (bn)")
    print(Fore.LIGHTGREEN_EX + "5. Marathi (mr)")
    print(Fore.LIGHTGREEN_EX + "6. Gujarati (gu)")
    print(Fore.LIGHTGREEN_EX + "7. Malayalam (ml)")
    print(Fore.LIGHTGREEN_EX + "8. Punjabi (pa)")
    print(Fore.LIGHTMAGENTA_EX + "9. Spanish (es)")
    choice = input(Fore.CYAN + "➡️ Please select the target language number (1-9): ")
    language_dict = {
        "1": "hi",
        "2": "ta",
        "3": "te",
        "4": "bn",
        "5": "mr",
        "6": "gu",
        "7": "ml",
        "8": "pa",
        "9": "es"
    }
    return language_dict.get(choice, "es")

def main():
    print(Fore.LIGHTBLUE_EX + Style.BRIGHT + "\nWelcome to the Real-Time Speech Translator! 🌟\n")
    target_language = display_language_options()
    original_text = speech_to_text()
    if original_text:
        translated_text = translate_text(original_text, target_language)
        print(Fore.LIGHTCYAN_EX + "🔊 Speaking the translation...")
        speak(translated_text, language=target_language)
        print(Fore.LIGHTGREEN_EX + Style.BRIGHT + "\n✅ Translation and Speech Completed.\n")
    else:
        print(Fore.RED + Style.BRIGHT + "\n❌ No valid speech input detected. Please try again.\n")

if __name__ == "__main__":
    main()
