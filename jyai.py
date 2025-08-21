import speech_recognition as sr
import webbrowser
import pyttsx3
import wikipedia
import os

engine=pyttsx3.init()
voice=engine.getProperty('voices')

def s(text):
    r=engine.say(text)
    engine.runAndWait()
s("hii yashaswi this is jk")
def command():
    r = sr.Recognizer()
    print("listening..")
    with sr.Microphone() as source:  # ← FIXED HERE
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("processing...")
        audio_text = r.recognize_google(audio, language='en-in')
        print(audio_text)
    except Exception as e:
        print("say again..")
        audio_text = None
    return audio_text

c=1
while c==1:
    audio_text=command().lower()
    if "open youtube" in audio_text:
        s("opening youtube yashawi")
        url="https://www.youtube.com"
        webbrowser.open(url)
    elif "open google" in audio_text:
        s("opening google yashaswi")
        url="https://www.google.com"
        webbrowser.open(url)
    elif " wikipedia" in audio_text:
        s("searching wikipedia......yashaswi")
        audio_text = audio_text.replace("wikipedia", "")
        results = wikipedia.summary(audio_text, sentences  =1)
        print(results)
    elif "open vs code" in audio_text:
        s("opening vs code yashaswi")
        parth="C:/Users/jakka/OneDrive/文档/Custom Office Templates/OneDrive/Desktop/Visual Studio Code.lnk"
        os.startfile(parth)
    elif 'hello' in audio_text:
        c=c+1
        s("thank u yashaswi")
