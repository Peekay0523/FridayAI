import time
import speech_recognition as sr
import pyttsx3
import winsound
import requests
from datetime import datetime

# =====================
# SPEAK FUNCTION
# =====================
def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    engine.stop()

# =====================
# BEEP SOUND
# =====================
def beep():
    winsound.Beep(1000, 200)

# =====================
# LISTEN FUNCTION
# =====================
def listen_name():
    speak("Please enter code name")
    time.sleep(0.3)
    beep()

    with sr.Microphone() as source:
        print("Listening for your code name...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        name = recognizer.recognize_google(audio)
        print(f"You said: {name}")
        return name
    except sr.UnknownValueError:
        print("Sorry, I could not understand what you said.")
        return None
    except sr.RequestError:
        print("Could not request results; check your internet connection.")
        return None

# =====================
# LOCAL TASK HANDLER
# =====================
def handle_task(user_text):
    user_text = user_text.lower()

    # Math calculations
    if any(op in user_text for op in ["+", "-", "*", "/", "**"]):
        try:
            result = eval(user_text)
            speak(f"The answer is {result}")
            return
        except:
            speak("Sorry, I could not calculate that.")
            return

    # Time and date
    if "time" in user_text:
        now = datetime.now().strftime("%H:%M")
        speak(f"The current time is {now}")
        return

    if "date" in user_text:
        today = datetime.now().strftime("%Y-%m-%d")
        speak(f"Today's date is {today}")
        return

    # Weather using free OpenWeatherMap API
    if "weather" in user_text:
        speak("Which city?")
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source)
            audio = recognizer.listen(source)
        try:
            city = recognizer.recognize_google(audio)
        except:
            speak("Sorry, I didn't catch the city name.")
            return

        api_key = "YOUR_OPENWEATHERMAP_API_KEY"  # free tier key
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={api_key}"
        try:
            response = requests.get(url).json()
            if response.get("main"):
                temp = response["main"]["temp"]
                desc = response["weather"][0]["description"]
                speak(f"The temperature in {city} is {temp}°C with {desc}")
            else:
                speak(f"Could not get weather for {city}.")
        except:
            speak("Failed to fetch weather.")
        return

    # Greetings
    if "hello" in user_text or "hi" in user_text:
        speak("Hello! How can I help you today?")
        return

    # Default fallback
    speak("Sorry, I cannot handle that task yet.")

# =====================
# CHAT LOOP
# =====================
def chat_loop():
    speak("How can I assist you today? You can say 'exit' anytime to stop.")

    while True:
        speak("I'm listening...")
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source)
            audio = recognizer.listen(source)

        try:
            user_text = recognizer.recognize_google(audio)
            print(f"You: {user_text}")
        except (sr.UnknownValueError, sr.RequestError):
            speak("Sorry, I didn't catch that.")
            continue

        if user_text.lower() in ("exit", "stop", "goodbye"):
            speak("Goodbye!")
            break

        handle_task(user_text)

# =====================
# MAIN FUNCTION
# =====================
recognizer = sr.Recognizer()

def main():
    speak("Voice assistant activated. Say code name or say stop to exit.")
    name = ""

    while name != "Friday":
        name = listen_name()
        if not name:
            continue

        if name.lower() == "stop":
            speak("Goodbye!")
            return
        elif name == "Friday":
            response = "Hello Mr PK, nice to meet you! My name is Friday. How can I assist you today?"
            print(response)
            speak(response)
            chat_loop()
        else:
            speak("Sorry, the name code is incorrect!")

if __name__ == "__main__":
    main()



