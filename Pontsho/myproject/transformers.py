import time
import speech_recognition as sr
import pyttsx3
import winsound
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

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

    # Use local DialoGPT AI
    input_ids = tokenizer.encode(user_text + tokenizer.eos_token, return_tensors='pt')
    chat_history_ids = model.generate(input_ids, max_length=500, pad_token_id=tokenizer.eos_token_id)
    response = tokenizer.decode(chat_history_ids[:, input_ids.shape[-1]:][0], skip_special_tokens=True)
    speak(response)
    print(f"Friday: {response}")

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
from datetime import datetime

recognizer = sr.Recognizer()

# Load Hugging Face DialoGPT model
tokenizer = AutoTokenizer.from_pretrained("microsoft/DialoGPT-medium")
model = AutoModelForCausalLM.from_pretrained("microsoft/DialoGPT-medium")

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
