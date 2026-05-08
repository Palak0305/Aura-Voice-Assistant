import webbrowser
from data.music_library import music_library
from utils.speech import speak

def play_music_online(command):
    for name, link in music_library.items():
        if name in command:
            webbrowser.open(link)
            speak(f"Playing {name}")
            return
    speak("Song not found")