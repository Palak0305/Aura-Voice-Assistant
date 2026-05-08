import speech_recognition as sr
import winsound
import os
import time
from utils.speech import speak
from features.calculator import calculate_expression
from features.camera import capture_photo, show_photo
from features.typing_mode import continuous_typing
from features.music import play_music_online
from features.system_apps import *
from features.websites import open_website
from features.search import search_google
from features.date_time import get_time, get_date

recognizer = sr.Recognizer()
 
Wake_word = "hey aura"
activated = False

while True:
    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=1)
            
            if not activated:
                print("Listening for wake word...")
                audio = recognizer.listen(
                    source,
                    timeout=15,
                    phrase_time_limit=5
                )

                command = recognizer.recognize_google(audio).lower()
                print(f"Heard: {command}")

                if Wake_word in command:
                    activated = True
                    winsound.Beep(1000, 500)
                    speak("Aura activated. How can I help you?")
                else:
                    continue

            audio = recognizer.listen(
                source,
                timeout=15,
                phrase_time_limit=5
            )

            command = recognizer.recognize_google(audio).lower()
            print(f"Heard: {command}")

            #TIME AND DATE
            if "current time" in command:
                current_time = get_time()
                print(current_time)
                speak(f"The time is {current_time}")

            elif "today's date" in command:
                current_date = get_date()
                print(current_date)
                speak(f"Today's date is {current_date}")

            #WEBSITES
            elif open_website(command):
                pass

            #MUSIC
            elif "play" in command:
                play_music_online(command)

            #CALCULATOR
            elif "calculate" in command:
                speak("Calculating")
                result = calculate_expression(command)
              
                if result is not None:
                    print(f"Result: {result}")
                    speak(f"The answer is {result}")
                else:
                    speak("Sorry, I could not calculate that")

            # SYSTEM APPS
            elif "open calculator" in command:
                open_calculator()

            elif "open notepad" in command:
                open_notepad()

            elif "open command prompt" in command:
                open_cmd()

            elif "open file explorer" in command:
                open_explorer()

            elif "open control panel" in command:
                open_control_panel()

            elif "open task manager" in command:
                open_task_manager()

            elif "open settings" in command:
                open_settings()

            elif "open paint" in command:
                open_paint()

            elif "open media player" in command:
                open_media_player()

            elif "open camera" in command:
                open_camera()

            # CAMERA
            elif "take photo" in command or "click photo" in command:
                speak("Capturing photo")
                capture_photo()

            elif "show photo" in command:
                show_photo()

            # TYPING MODE
            elif "start typing" in command or "write continuously" in command:
                os.system("notepad")
                time.sleep(2)
                continuous_typing()

            # SEARCH
            elif "search for" in command:
                search_google(command)

            # EXIT
            elif "exit" in command or "quit" in command:
                speak("Goodbye!")
                break

            else:
                speak("Sorry, I didn't understand that command.")

    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")

    except sr.WaitTimeoutError:
        print("Listening timed out while waiting for audio.")

    except Exception as e:
        print("Error:", e)