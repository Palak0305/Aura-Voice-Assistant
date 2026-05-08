import cv2
import os
import time
from datetime import datetime
from utils.speech import speak

last_photo = None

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
        os.startfile(filename)

    else:
        speak("Failed to capture photo")

    cap.release()


def show_photo():
    if last_photo:
        os.startfile(last_photo)
        speak("Here is your photo")
    else:
        speak("No photo found")