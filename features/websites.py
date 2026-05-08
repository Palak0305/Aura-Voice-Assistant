import webbrowser
from utils.speech import speak

def open_website(command):
    websites = {
        "youtube": "https://www.youtube.com",
        "google": "https://www.google.com",
        "instagram": "https://www.instagram.com",
        "whatsapp": "https://www.whatsapp.com",
        "linkedin": "https://www.linkedin.com",
        "github": "https://www.github.com",
        "twitter": "https://www.twitter.com",
        "facebook": "https://www.facebook.com",
        "pinterest": "https://www.pinterest.com",
        "snapchat": "https://www.snapchat.com",
        "chat gpt": "https://chat.openai.com"
    }

    for name, url in websites.items():
        if f"open {name}" in command:
            webbrowser.open(url)
            speak(f"Opening {name}")
            return True

    return False