import webbrowser
from utils.speech import speak

def search_google(command):
    search_query = command.replace("search for", "").strip()
    webbrowser.open(
        f"https://www.google.com/search?q={search_query}"
    )
    speak(f"Searching for {search_query}")