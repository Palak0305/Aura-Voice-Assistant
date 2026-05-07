import speech_recognition as sr
import webbrowser
import pyttsx3
import time
import os
import winsound
import cv2
import math
import re
import pyautogui
from datetime import datetime

last_photo = None

recognizer = sr.Recognizer()

Wake_word = "hey assistant"
activated = False

def speak(text):
    try:
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
        time.sleep(0.5)
    except Exception as e:
        print(f"Error occurred while speaking: {e}")

def calculate_expression(command):
    try:
        expression = command.replace("calculate", "").lower().strip()

        expression = expression.replace("what is", "")
        expression = expression.replace("by", "")
        expression = expression.replace("the", "")

        expression = expression.replace("plus", "+")
        expression = expression.replace("minus", "-")
        expression = expression.replace("into", "*")
        expression = expression.replace("multiplied", "*")
        expression = expression.replace("times", "*")
        expression = expression.replace("divided", "/")

        expression = expression.replace("power", "**")

        if "square root" in expression:
            num = re.findall(r'\d+', expression)
            if num:
                return math.sqrt(float(num[0]))
            
        if "percent of" in expression:
            parts = expression.split("percent of")
            num1 = float(parts[0].strip())
            num2 = float(parts[1].strip())
            return (num1 / 100) * num2

        print("Final expression:", expression)  

        result = eval(expression)
        return result

    except Exception as e:
        print("Error:", e)
        return None
        
def capture_photo():
    global last_photo
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        speak("Camera not working")
        return

    time.sleep(2) 

    ret, frame = cap.read()

    if ret:
        folder = "photos"
        os.makedirs(folder, exist_ok=True)

        filename = os.path.join(
            folder,
            f"photo_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
        )

        cv2.imwrite(filename, frame)
        last_photo = filename 

        speak("Photo captured")
        print(f"Saved at {filename}")

        cv2.imshow("Captured Photo", frame)
        cv2.waitKey(3000)
        cv2.destroyAllWindows()

        os.startfile(filename)

    else:
        speak("Failed to capture photo")

    cap.release()
    
def continuous_typing():
    speak("Start speaking. Say stop to end.")

    while True:
        try:
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = recognizer.listen(source, timeout=10, phrase_time_limit=5)
                text = recognizer.recognize_google(audio).lower()

                print("You said:", text)

                if "stop" in text:
                    speak("Stopping typing")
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
            
music_library = {
    "tum hi ho": "https://www.youtube.com/watch?v=Umqb9KENgmk",
    "raabta": "https://www.youtube.com/watch?v=zlt38OOqwDc",
    "kesariya": "https://www.youtube.com/watch?v=BddP6PYo2gs",
    "tera ban jaunga": "https://www.youtube.com/watch?v=Qdz5n1Xe5Qo",
    "janam janam": "https://www.youtube.com/watch?v=v0UXgoJ5m3o",
    "hawayein": "https://www.youtube.com/watch?v=cYOB941gyXI",
    "pehla nasha": "https://www.youtube.com/watch?v=S7d8j2l7F7M",
    "agar tum saath ho": "https://www.youtube.com/watch?v=sK7riqg2mr4",
    "kaun tujhe": "https://www.youtube.com/watch?v=atVof3pjT-I",
    "dil diyan gallan": "https://www.youtube.com/watch?v=SAcpESN_Fk4"
}

def play_music_online(command):
    for name, link in music_library.items():
        if name in command:
            webbrowser.open(link)
            speak(f"Playing {name}")
            return
    speak("Song not found")

while True:    
    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=1)
            
            if not activated:
                print("Listening for wake word...")
                audio = recognizer.listen(source,timeout=15,phrase_time_limit=5)
                command = recognizer.recognize_google(audio).lower()
                print(f"Heard: {command}")
        
                if Wake_word in command:
                    activated = True
                    winsound.Beep(1000, 500)    
                    speak("Yes, how can I assist you?")
                    print("Listening for command...")
                else:
                    print("Wake word not detected. Ignoring command.")
                    continue
                     
            audio = recognizer.listen(source,timeout=15,phrase_time_limit=5)
            command = recognizer.recognize_google(audio).lower()
            print(f"Heard: {command}")
            
         #time
        if "current time" in command:
            print("Fetching current time...")
            current_time = datetime.now().strftime("%I:%M %p")
            print(f"The time is {current_time}")
            speak(f"The time is {current_time}")
            
        #date
        elif "today's date" in command:
            print("Fetching today's date...")
            current_date = datetime.now().strftime("%B %d, %Y")
            print(f"Today's date is {current_date}")
            speak(f"Today's date is {current_date}")
            
        #websites
        elif "open youtube" in command:
            webbrowser.open("https://www.youtube.com")
            speak("Opening YouTube")
            
        elif "play" in command:
            play_music_online(command)
        
        elif "open google" in command:
            webbrowser.open("https://www.google.com")
            speak("Opening Google")
            
        elif "open snapchat" in command:
            webbrowser.open("https://www.snapchat.com")
            speak("Opening Snapchat")
            
        elif "open instagram" in command:
            webbrowser.open("https://www.instagram.com")
            speak("Opening Instagram")
            
        elif "open whatsapp" in command:
            webbrowser.open("https://www.whatsapp.com")
            speak("Opening WhatsApp")
            
        elif "open linkedin" in command:
            webbrowser.open("https://www.linkedin.com")
            speak("Opening LinkedIn")
            
        elif "open github" in command:
            webbrowser.open("https://www.github.com")
            speak("Opening GitHub")
            
        elif "open twitter" in command:
            webbrowser.open("https://www.twitter.com")
            speak("Opening Twitter")
            
        elif "open facebook" in command:
            webbrowser.open("https://www.facebook.com")
            speak("Opening Facebook")
            
        elif "open pinterest" in command:
            webbrowser.open("https://www.pinterest.com")
            speak("Opening Pinterest")
            
        elif "chat gpt" in command:
            webbrowser.open("https://chat.openai.com")
            speak("Opening ChatGPT")
            
            
        #system apps
        elif "open calculator" in command:
            os.system("calc")
            speak("Opening Calculator")
            
        elif "calculate" in command:
            speak("Calculating")

            result = calculate_expression(command)
  
            if result is not None:
                print(f"Result: {result}")
                speak(f"The answer is {result}")
            else:
                speak("Sorry, I could not calculate that")
            
        elif "open notepad" in command:
            os.system("notepad")
            speak("Opening Notepad")
            
        elif "start typing" in command or "write continuously" in command:
            os.system("notepad")
            time.sleep(2)
            continuous_typing()
            
        elif "open command prompt" in command:
             os.system("start cmd")
             speak("Opening Command Prompt")

        elif "open file explorer" in command:
            os.system("explorer")
            speak("Opening File Explorer")

        elif "open control panel" in command:
            os.system("control")
            speak("Opening Control Panel")

        elif "open task manager" in command:
            os.system("taskmgr")
            speak("Opening Task Manager")

        elif "open settings" in command:
             os.system("start ms-settings:")
             speak("Opening Settings")
            
        elif "open paint" in command:
            os.system("mspaint")
            speak("Opening Paint")
            
        elif "open media player" in command:
            os.system("start wmplayer")
            speak("Opening Media Player")

        elif "open camera" in command:
            os.system("start microsoft.windows.camera:")
            speak("Opening Camera")
            
        elif "take photo" in command or "click photo" in command:
            speak("Capturing photo")
            capture_photo()
            
        elif "show photo" in command:
            if last_photo:
                    os.startfile(last_photo)
                    speak("Here is your photo")
            else:
                    speak("No photo found")
            
        #search
        elif "search for" in command:
            search_query = command.replace("search for", "").strip()
            webbrowser.open(f"https://www.google.com/search?q={search_query}")
            speak(f"Searching for {search_query}")
            
        #exit
        elif "exit" in command or "quit" in command:
            speak("Goodbye!")
            break
        
        else:
            speak("Sorry, I didn't understand that command.")
            
    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")
        
    except sr.WaitTimeoutError:
        print("Listening timed out while waiting for audio.")
    