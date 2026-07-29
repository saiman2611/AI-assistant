import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
from openai import OpenAI
import sys # My brain 

newsapi = "327dc4841dd54ffaac16040e0ce5289b" # Generate ur own news api key  

def aiProcess(command):
    client = OpenAI(
        api_key="OPENAI_API_KEY", # cant share mine
    )

    completion = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {
                "role": "system",
                "content": "You are a virtual assistant named Jarvis skilled in general tasks like Alexa and Google Cloud"
            },
            {
                "role": "user",
                "content": command
            }
        ]
    )

    return completion.choices[0].message.content



def ProcessCommand(c):
    c = c.lower()
    print("Command received:", c)

    if "shutdown" in c or "shut down" in c:
            speak("Shutting down. Goodbye Boss.")
            sys.exit()

    elif "open google" in c:
        print("Opening Google")
        webbrowser.open_new_tab("https://google.com")

    elif "open instagram" in c:
        print("Opening Instagram")
        webbrowser.open_new_tab("https://instagram.com")

    elif "open youtube" in c:
        print("Opening YouTube")
        webbrowser.open_new_tab("https://youtube.com")

    elif "open linkedin" in c:
        print("Opening LinkedIn")
        webbrowser.open_new_tab("https://in.linkedin.com/")

    elif c.startswith("play"):
        # Remove only the word "play" and get the song name
        song = c.replace("play", "", 1).strip()

        print("Song requested:", song)

        if song in musicLibrary.music:
            speak(f"Playing {song}")
            webbrowser.open_new_tab(musicLibrary.music[song])

        else:
            speak("Sorry Boss, I couldn't find that song.")
            print("Available songs:", list(musicLibrary.music.keys()))

    elif "news" in c:
        req = requests.get(
            f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}"
        )

        if req.status_code == 200:
            # Parse the JSON response
            data = req.json()

            # Extract the articles
            articles = data.get("articles", [])

            # Speak the headlines
            for article in articles:
                speak(article["title"])

        else:
            speak("Sorry Boss, I couldn't fetch the news.")
            print(req.status_code, req.text)

    else:
        # Let OpenAI handle the request 
        output = aiProcess(c)
        speak(output)
    

    

def speak(text):
    # speak() now creates its own engine each time.
    engine = pyttsx3.init()

    engine.setProperty("rate", 140)
    engine.setProperty("volume", 1.0)

    voices = engine.getProperty("voices")
    engine.setProperty("voice", voices[0].id)

    engine.say(text)
    engine.runAndWait()
    engine.stop()


r = sr.Recognizer()

speak("Initializing Jarvis")

while True:
    try:
        with sr.Microphone() as source:
            print("Adjusting for ambient noise...")
            r.adjust_for_ambient_noise(source, duration=1)

            print("Listening...")
            audio = r.listen(source, timeout=5, phrase_time_limit=5)

        print("Recognizing...")

        word = r.recognize_google(audio)
        print("You said:", word)

        if "hello jarvis" in word.lower():
            speak("Yes Boss")

            # Listen for command
            with sr.Microphone() as source:
                print("JARVIS Active...")
                audio = r.listen(source)

            command = r.recognize_google(audio)
            ProcessCommand(command)

    except sr.UnknownValueError:
        print("I couldn't understand what you said.")

    except sr.WaitTimeoutError:
        print("You didn't say anything.")

    except sr.RequestError as e:
        print("Google API Error:", e)

    except Exception as e:
        print(type(e).__name__, e)