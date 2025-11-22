import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import sounddevice as sd
import numpy as np



class SDMicrophone:
    def __init__(self, device=None, samplerate=16000, channels=1):
        self.device = device
        self.samplerate = samplerate
        self.channels = channels

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        pass

    def listen(self, recognizer):
        print("Listening...")

        duration = 4  # seconds to record
        audio_data = sd.rec(int(duration * self.samplerate), 
                            samplerate=self.samplerate, 
                            channels=self.channels, 
                            dtype='int16')
        sd.wait()

        audio_np = np.array(audio_data, dtype=np.int16).tobytes()
        return sr.AudioData(audio_np, self.samplerate, 2)


engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()



def listen():
    recognizer = sr.Recognizer()

    with SDMicrophone() as mic:
        audio = mic.listen(recognizer)

    try:
        print("Recognizing...")
        command = recognizer.recognize_google(audio, language='en-in')
        print("You said:", command)
        return command.lower()
    except Exception:
        speak("Sorry, I didn't understand. Please repeat.")
        return ""

def run_assistant():
    speak("Hello, I am your personal assistant. How can I help you?")

    while True:
        command = listen()

        if command == "":
            continue

        if "time" in command:
            now = datetime.datetime.now().strftime("%I:%M %p")
            speak("The time is " + now)

        elif "open youtube" in command:
            speak("Opening YouTube")
            webbrowser.open("https://youtube.com")

        elif "open google" in command:
            speak("Opening Google")
            webbrowser.open("https://google.com")

        elif "stop" in command or "bye" in command or "exit" in command:
            speak("Goodbye!")
            break

        else:
            speak("You said " + command)

run_assistant()
