import speech_recognition as sr

def s2t():
    r= sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold =0.5
        audio= r.listen(source,0,7)

    try:
        quary= r.recognize_google(audio, language="en-in")
        return quary

    except Exception as e:
        return "None" 
store= s2t()
print(store)    