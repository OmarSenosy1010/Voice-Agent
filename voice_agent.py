import speech_recognition as sr
from gtts import gTTS
from pydub import AudioSegment
from pydub.playback import play
import requests
import os
import tempfile
import re

API_URL = 'http://127.0.0.1:5000'

r = sr.Recognizer()


def speak(text, lang='en'):
    """Convert text to speech and play it (cross-platform via pydub)."""
    tts = gTTS(text=text, lang=lang)
    fd, path = tempfile.mkstemp(suffix='.mp3')
    os.close(fd)
    tts.save(path)
    # load and play
    sound = AudioSegment.from_file(path, format='mp3')
    play(sound)
    os.remove(path)


def listen(timeout=5, phrase_time_limit=6):
    with sr.Microphone() as source:
        print('Listening...')
        r.adjust_for_ambient_noise(source, duration=0.6)
        audio = r.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
    try:
        text = r.recognize_google(audio)
        print('Recognized:', text)
        return text.lower()
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that.")
        return ''
    except sr.RequestError:
        speak('Speech service unavailable.')
        return ''


def list_schedules():
    try:
        resp = requests.get(f"{API_URL}/schedules")
        resp.raise_for_status()
        data = resp.json()
    except Exception as e:
        speak('Could not fetch schedules from API.')
        return

    available = [s for s in data if s.get('status') == 'available']
    if not available:
        speak('No available slots.')
        return

    speak('Available slots are:')
    for s in available:
        speak(s['slot'])



def normalize_time_string(t):
    """Normalize time string by removing non-alphanumeric characters for easier matching."""
    return re.sub(r'[^0-9a-z]', '', t.lower())

def book_by_time_string(time_str):
    time_str_norm = normalize_time_string(time_str)
    try:
        resp = requests.get(f"{API_URL}/schedules")
        resp.raise_for_status()
        data = resp.json()
    except Exception:
        speak('Cannot reach booking API.')
        return

    for s in data:
        slot_norm = normalize_time_string(s['slot'])
        if time_str_norm in slot_norm:
            if s['status'] == 'available':
                post = requests.post(f"{API_URL}/book", json={'id': s['id']})
                if post.status_code == 200:
                    speak(f"Your appointment at {s['slot']} is booked.")
                    return
                else:
                    speak('Sorry, I could not book that slot.')
                    return
            else:
                speak('That slot is already booked.')
                return

    speak('I could not find that slot.')


if __name__ == '__main__':
    speak('Hello, I am your scheduling assistant.')
    while True:
        speak('How can I help you? Say: list , or book a slot, or exit.')
        cmd = listen()
        if not cmd:
            continue
        if 'list' in cmd or 'available' in cmd or 'schedule' in cmd:
            list_schedules()
        elif 'book' in cmd:
            speak('Please say the time you want to book, for example eleven AM or 10:00 AM')
            time_input = listen()
            if time_input:
                book_by_time_string(time_input)
        elif 'exit' in cmd or 'stop' in cmd or 'quit' in cmd:
            speak('Goodbye!')
            break
        else:
            speak("I didn't understand. Please say 'list' or 'book' or 'exit'.")