import pyttsx3
import datetime

engine= pyttsx3.init()


rate= engine.getProperty('rate')

engine.setProperty('rate',rate-70)

greet=("welcome back sir. Have a great day: ")
engine.say(greet)
engine.runAndWait()
print(greet)

def speak(sentence):
    engine.say(sentence)
    engine.runAndWait()
    print("Bot: "+ sentence)

def give_output(sentence):
    if sentence == "":
        pass
    elif "hello" in sentence:
        speak("hey man what going on.")
    elif "help" in sentence:
        speak(" Please tell me! how can i help you sir?")
    elif "goodnight" in sentence:
        speak("good night sir have a sweet dream.")
    elif "goodmorning" in sentence:
        speak("a very good morning sir! have a good day.") 
    elif "how are you?" in sentence:
        speak("i am good what about you?")
    elif "bye" in sentence:
        speak("bye sir! take care and have a wonderful day!")     
    else:
        speak("could you please clarify again!")

while True:
    sentence=input("Enter your quary: ")        
    give_output(sentence)                   