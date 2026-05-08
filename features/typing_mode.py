import speech_recognition as sr
import pyautogui
from utils.speech import speak

recognizer = sr.Recognizer()

def continuous_typing():
    speak("Start speaking. Say finish to end.")

    while True:
        try:
            with sr.Microphone() as source:

                recognizer.adjust_for_ambient_noise(source, duration=0.5)

                audio = recognizer.listen(
                    source,
                    timeout=10,
                    phrase_time_limit=5
                )

                text = recognizer.recognize_google(audio).lower()

                print("You said:", text)

                if "finish" in text:
                    speak("finishing typing")
                    break

                text = text.replace("comma", ",")
                text = text.replace("full stop", ".")
                text = text.replace("period", ".")
                text = text.replace("question mark", "?")
                text = text.replace("exclamation mark", "!")
                text = text.replace("colon", ":")
                text = text.replace("semicolon", ";")

                if "new line" in text:
                    pyautogui.press("enter")

                pyautogui.write(text + " ", interval=0.03)

        except sr.UnknownValueError:
            print("Could not understand")

        except sr.WaitTimeoutError:
            print("Listening timeout")