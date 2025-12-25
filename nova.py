
"""
AI NOVA - A Python-based personal voice assistant.

This assistant uses Google Gemini API for intelligent responses,
speech_recognition for voice input, and pyttsx3 for voice output.
It activates on the wake word "Nova" and can handle basic commands
like telling the time/date, opening websites, and responding to
general queries via Gemini AI.
"""

import speech_recognition as sr
import pyttsx3
import google.generativeai as genai
import os
import datetime
import webbrowser
import time

# --- Configuration ---
WAKE_WORD = "nova" # Using "nova" as the wake word.
# Ensure your Gemini API key is set as an environment variable.
# For instructions on how to set it, refer to the README.md file.
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    # If the API key is not found, inform the user and exit.
    # The 'speak' function might not work here if TTS is not fully initialized,
    # so a print statement is also included for robustness.
    print("Error: GEMINI_API_KEY environment variable not set.")
    # Initialize a temporary engine just to speak this error, then exit.
    temp_engine = pyttsx3.init()
    temp_engine.say("Gemini API key not found. Please set the GEMINI_API_KEY environment variable.")
    temp_engine.runAndWait()
    exit()

# Configure the Google Gemini API with the retrieved key.
genai.configure(api_key=GEMINI_API_KEY)

# Initialize the Gemini Generative Model for conversational AI.
# 'gemini-pro' is a suitable model for text-based conversational responses.
model = genai.GenerativeModel('gemini-pro')

# --- Text-to-Speech (TTS) Initialization ---
# Initialize pyttsx3 engine for converting text to speech.
engine = pyttsx3.init()
# Adjust speech rate for a more natural delivery.
engine.setProperty('rate', 170) # Default rate is usually 200 words per minute.

def speak(text):
    """
    Converts the given text to speech and plays it aloud.

    Args:
        text (str): The text message to be spoken.
    """
    print(f"AI NOVA: {text}")
    try:
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"Error during text-to-speech: {e}")

# --- Speech-to-Text (STT) Initialization ---
# Initialize the recognizer for speech-to-text conversion.
recognizer = sr.Recognizer()

def _listen_for_speech_input(timeout=5):
    """
    Listens for user's voice input from the microphone and converts it to text.

    Args:
        timeout (int): The maximum number of seconds to wait for speech to start.
                       If set to None, it will wait indefinitely.

    Returns:
        str: The transcribed text in lowercase, or an empty string if:
             - No speech is detected within the timeout.
             - Speech is unintelligible.
             - An error occurs with the speech recognition service.
    """
    with sr.Microphone() as source:
        # Adjust for ambient noise to improve recognition accuracy.
        recognizer.adjust_for_ambient_noise(source)
        try:
            print("Listening...")
            audio = recognizer.listen(source, timeout=timeout)
            text = recognizer.recognize_google(audio).lower()
            print(f"You said: {text}")
            return text
        except sr.WaitTimeoutError:
            # No speech detected within the specified timeout.
            print("No speech detected.")
            return ""
        except sr.UnknownValueError:
            # Speech was detected but could not be understood.
            print("Sorry, I could not understand your audio.")
            return ""
        except sr.RequestError as e:
            # Error with the Google Speech Recognition service.
            print(f"Could not request results from Google Speech Recognition service; {e}")
            return ""
        except Exception as e:
            # Catch any other unexpected errors during speech recognition.
            print(f"An unexpected error occurred during speech recognition: {e}")
            return ""

def main():
    """
    Main function to run the AI NOVA assistant.
    It continuously listens for the wake word, then for commands,
    and responds accordingly using TTS or Gemini AI.
    """
    speak("AI Nova activated. Waiting for wake word 'Nova'.")
    while True:
        print(f"Listening for wake word '{WAKE_WORD}'...")
        # Listen indefinitely for the wake word.
        speech_input = _listen_for_speech_input(timeout=None) 

        if WAKE_WORD in speech_input:
            speak("Yes, how can I help you?")
            # After wake word, listen for the actual command with a timeout.
            command = _listen_for_speech_input(timeout=5)

            if "tell time" in command:
                current_time = datetime.datetime.now().strftime("%I:%M %p")
                speak(f"The current time is {current_time}")
            elif "tell date" in command:
                current_date = datetime.datetime.now().strftime("%A, %B %d, %Y")
                speak(f"Today is {current_date}")
            elif "open google" in command:
                speak("Opening Google.")
                webbrowser.open("https://www.google.com")
            elif "open youtube" in command:
                speak("Opening YouTube.")
                webbrowser.open("https://www.youtube.com")
            elif "exit" in command or "stop assistant" in command:
                speak("Goodbye!")
                break
            else:
                # If a command was received but not one of the basic ones, send to Gemini.
                if command: 
                    try:
                        print(f"Sending to Gemini: {command}")
                        # Check if the Gemini model is initialized before making a call.
                        if 'model' in globals() and model:
                            response = model.generate_content(command)
                            # Check if the response contains text content.
                            if response.text:
                                speak(response.text)
                            else:
                                speak("I couldn't get a clear response from Gemini.")
                        else:
                            speak("Gemini model not initialized. Please check API key configuration.")
                    except Exception as e:
                        speak(f"An error occurred while communicating with Gemini API: {e}")
                else:
                    # If no command was understood after the wake word.
                    speak("I didn't catch that. Can you please repeat?")

if __name__ == "__main__":
    main()

