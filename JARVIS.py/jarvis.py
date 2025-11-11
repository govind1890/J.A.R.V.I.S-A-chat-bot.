import pyttsx3
import datetime
import speech_recognition as sr
import wikipedia
import webbrowser
import os
import random


engine = pyttsx3.init()
voices= engine.getProperty('voices')
engine.setProperty('voices', voices[0].id)



def speak(audio):
    #rate= engine.getProperty('rate')
    #engine.setProperty('rate',rate-100)

    engine.say(audio)
    engine.runAndWait()
    print(f"Bot: {audio}\n")
    
def wishMe():

    hour= int(datetime.datetime.now().hour)
    print(hour)
    if hour >= 0 and hour < 12:
        speak("Good morning")

    elif hour >=12 and hour <18:
        speak("Good afternoon")

    else:
        speak("Good Evening") 
    speak("i am jarvis sir! Please tell me how can i help  you?")      

def takeCommand():

    r= sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold =0.5
        audio= r.listen(source,0,7)

    try:
        quary= r.recognize_google(audio, language="en-in")
        print(f"User said: {quary}")
        return quary

    except Exception as e:
        print("say that agin please...")
        return "None" 
    
wishMe()
while True:
        quary= takeCommand().lower()
        #logic for taske based on quary

        if 'wikipedia' in quary:

            speak("Searching wikipedia....")
            quary= quary.replace("wikipedia","")
            results= wikipedia.summary(quary,sentences=2)
            speak("Accourding to wikipedia....")
            speak(results)

        elif "open youtube" in quary:
            webbrowser.open("youtube.com")

        elif "open google" in quary:
            speak('now we opening google sir...')
            webbrowser.open("google.com")

        elif "open spotify" in quary:
            webbrowser.open("spotify.com")

        elif "play music" in quary:
            speak("enjoy music sir...")
            music_dir= 'G:\\New music' 
            songs= os.listdir(music_dir)
            li= random.randint(0,len(songs))
            os.startfile(os.path.join(music_dir,songs[li]))

        elif "hello" in quary:
            speak("hii sir , Please tell me how can i help you...")  

        elif "good bye" in quary:
            speak("good bye sir,have a good day..")
            break

