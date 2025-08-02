import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
recognizer=sr.Recognizer()
engine=pyttsx3.init()
newsapi="a7637e678f4c4827989d036f6e8cbf22"
def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")   
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com") 
    elif c.lower().startswith("play"):
        song=c.lower().split(" ")[1]
        link=musicLibrary.music[song]      
        webbrowser.open(link) 
   
    elif "news" in c.lower():
        r=requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}")
        if r.status_code==200:
            #parse the json response
            data=r.json()
            #extract the headlines
            articales=data.get('articales',[])
            #print the headlines
            for artical in articales:
                speak(artical['title'])
   

        


if __name__=="__main__":
    #speak("saksham do the study every day go to school every day")
    speak("Initilizing Jarvis......")
    while True:    
    # obtain audio from the microphone
    #listen for the wake word "Jarvis"
       r = sr.Recognizer() 
 
       print("recognizing.....")
       try:
          with sr.Microphone() as source:
              print("Listening......")
              audio = r.listen(source,timeout=2,phrase_time_limit=1)
          word=r.recognize_google(audio)
          if(word.lower() == "jarvis"):
               speak("Ya")
               with sr.Microphone() as source:
                 print("Jarvis Active......")
                 audio = r.listen(source)
                 command=r.recognize_google(audio)
              
                 processCommand(command)
            
       except Exception as e:
           print("Error; {0}".format(e))      
  