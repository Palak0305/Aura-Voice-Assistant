import pyttsx3
import time

def speak(text): 
    try: 
        engine = pyttsx3.init()
        
        voices = engine.getProperty('voices')
        engine.setProperty('voice', voices[2].id)
        engine.setProperty('rate', 160)
        engine.setProperty('volume', 1.0)
        
        engine.say(text) 
        engine.runAndWait() 
        time.sleep(0.5) 
    except Exception as e: 
        print(f"Error occurred while speaking: {e}")