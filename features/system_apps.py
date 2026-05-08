import os
from utils.speech import speak

def open_calculator():
    os.system("calc")
    speak("Opening Calculator")

def open_notepad():
    os.system("notepad")
    speak("Opening Notepad")

def open_cmd():
    os.system("start cmd")
    speak("Opening Command Prompt")

def open_explorer():
    os.system("explorer")
    speak("Opening File Explorer")

def open_control_panel():
    os.system("control")
    speak("Opening Control Panel")

def open_task_manager():
    os.system("taskmgr")
    speak("Opening Task Manager")

def open_settings():
    os.system("start ms-settings:")
    speak("Opening Settings")

def open_paint():
    os.system("mspaint")
    speak("Opening Paint")

def open_media_player():
    os.system("start wmplayer")
    speak("Opening Media Player")

def open_camera():
    os.system("start microsoft.windows.camera:")
    speak("Opening Camera")