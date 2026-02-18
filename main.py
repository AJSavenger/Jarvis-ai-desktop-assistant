import speech_recognition as sr
import os
import pyttsx3
import webbrowser
import o
import datetime

def say(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()


def takeCommand():
    r =sr.Recognizer()
    with sr.Microphone() as source:
        r.pause_threshold= 0.6
        audio = r.listen(source)
        try:
            query = r.recognize_google(audio, language="en-in")
            print(f"user said: {query}")
            return query
        except Exception as e:
            return "Some Error occured. sorry"
say("hello world")
while True:
    print("listening....")
    text = takeCommand()
    sites=[["youtube","https://youtube.com"],["wikipedia","https://wikipedia.com"],["instagram","https://instagram.com"]]
    for site in sites:
        if f"open {site[0]}" in text.lower():
            webbrowser.open(site[1])
            say(f"opening {site[0]} sir...")   

    if "the time" in text.lower():
             strftime = datetime.datetime.now().strftime("%H:%M:%S")
             say(f"sir the time is {strftime}")

    if "open camera" in text.lower():
         os.system(f"start microsoft.windows.camera:")      
         say("opening camera")   


    