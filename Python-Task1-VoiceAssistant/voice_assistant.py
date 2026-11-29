# import datetime

# def voice_assistant():
#     print("Hello! I am your Voice Assistant.")
#     print("Type 'time' to check the time.")
#     print("Type 'date' to check today's date.")
#     print("Type 'exit' to close.")

#     while True:
#         command = input("\nYou: ").lower()

#         if command == "time":
#             print("Assistant:", datetime.datetime.now().strftime("%I:%M %p"))

#         elif command == "date":
#             print("Assistant:", datetime.date.today())

#         elif command == "exit":
#             print("Assistant: Goodbye!")
#             break

#         else:
#             print("Assistant: Sorry, I don't understand.")

# voice_assistant()








# import datetime
# import speech_recognition as sr
# import pyttsx3

# # Initialize text-to-speech engine
# engine = pyttsx3.init()

# def speak(text):
#     print("Assistant:", text)
#     engine.say(text)
#     engine.runAndWait()

# # Initialize speech recognizer
# recognizer = sr.Recognizer()

# def voice_assistant():
#     speak("Hello! I am your Voice Assistant.")
#     speak("You can ask me for the time or date.")
#     speak("Say exit to close the assistant.")

#     while True:
#         try:
#             with sr.Microphone() as source:
#                 print("\nListening...")
#                 recognizer.adjust_for_ambient_noise(source, duration=0.5)
#                 audio = recognizer.listen(
#                     source, timeout=5, phrase_time_limit=5
#                 )

#             print("Recognizing your voice...")

#             command = recognizer.recognize_google(audio).lower()
#             print("You:", command)

#             if "time" in command:
#                 current_time = datetime.datetime.now()
#                 speak("The current time is " +
#                       current_time.strftime("%I:%M %p"))

#             elif "date" in command:
#                 today = datetime.date.today()
#                 speak("Today's date is " + today.strftime("%B %d, %Y"))

#             elif "exit" in command or "stop" in command:
#                 speak("Goodbye!")
#                 break

#             else:
#                 speak("Sorry, I did not understand that command.")

#         except sr.WaitTimeoutError:
#             print("No speech detected. Please try again.")

#         except sr.UnknownValueError:
#             speak("Sorry, I could not understand your voice.")

#         except sr.RequestError:
#             speak("Speech recognition service is unavailable. Check your internet connection.")

#         except OSError as error:
#             print("Microphone error:", error)
#             speak("Please check your microphone connection.")
#             break

# voice_assistant()







# import pyaudio

# audio = pyaudio.PyAudio()

# print("Available input devices:\n")

# for i in range(audio.get_device_count()):
#     device = audio.get_device_info_by_index(i)

#     if device["maxInputChannels"] > 0:
#         print("Device Index:", i)
#         print("Device Name:", device["name"])
#         print("Input Channels:", device["maxInputChannels"])
#         print("-------------------------")

# print("\nDefault input device:")

# try:
#     print(audio.get_default_input_device_info())
# except Exception as e:
#     print("Error:", e)

# audio.terminate()







# import speech_recognition as sr

# recognizer = sr.Recognizer()

# print("Selected microphone: AMD Audio Device")
# print("Preparing microphone...")

# try:
#     with sr.Microphone(device_index=5) as source:
#         recognizer.adjust_for_ambient_noise(source, duration=2)

#         print("Speak now: Say 'Hello Assistant'")
#         audio = recognizer.listen(
#             source,
#             timeout=10,
#             phrase_time_limit=5
#         )

#     print("Processing your voice...")

#     text = recognizer.recognize_google(audio)
#     print("Recognized speech:", text)

# except sr.WaitTimeoutError:
#     print("No speech detected.")

# except sr.UnknownValueError:
#     print("Voice received, but speech was not understood.")

# except sr.RequestError as error:
#     print("Internet or recognition service error:", error)

# except Exception as error:
#     print("Error:", error)







# import speech_recognition as sr

# recognizer = sr.Recognizer()

# recognizer.dynamic_energy_threshold = True
# recognizer.pause_threshold = 1.0
# recognizer.non_speaking_duration = 0.5

# print("Microphone test started...")

# try:
#     with sr.Microphone(device_index=5) as source:
#         print("Adjusting for background noise...")
#         recognizer.adjust_for_ambient_noise(source, duration=3)

#         print("Energy threshold:", recognizer.energy_threshold)
#         print("Speak clearly: Hello assistant")

#         audio = recognizer.listen(
#             source,
#             timeout=15,
#             phrase_time_limit=8
#         )

#     print("Audio captured successfully!")
#     print("Recognizing speech...")

#     result = recognizer.recognize_google(
#         audio,
#         language="en-IN"
#     )

#     print("Recognized speech:", result)

# except sr.WaitTimeoutError:
#     print("No speech detected. Try speaking louder.")

# except sr.UnknownValueError:
#     print("Audio received, but words could not be recognized.")

# except sr.RequestError as error:
#     print("Recognition service error:", error)

# except Exception as error:
#     print("Other error:", error)





# import speech_recognition as sr

# recognizer = sr.Recognizer()

# recognizer.dynamic_energy_threshold = False
# recognizer.energy_threshold = 100
# recognizer.pause_threshold = 1.0

# print("Testing default AMD microphone...")

# try:
#     with sr.Microphone(device_index=1) as source:
#         print("Speak clearly: Hello assistant")
        
#         audio = recognizer.listen(
#             source,
#             timeout=15,
#             phrase_time_limit=6
#         )

#     print("Audio captured!")
#     print("Recognizing...")

#     text = recognizer.recognize_google(
#         audio,
#         language="en-IN"
#     )

#     print("SUCCESS! Recognized:", text)

# except sr.WaitTimeoutError:
#     print("No speech detected.")

# except sr.UnknownValueError:
#     print("Speech received, but words were not recognized.")

# except sr.RequestError as error:
#     print("Internet/service error:", error)

# except Exception as error:
#     print("Error:", error)





# import datetime
# import speech_recognition as sr
# import pyttsx3

# # Initialize text-to-speech engine
# engine = pyttsx3.init()
# engine.setProperty("rate", 160)
# engine.setProperty("volume", 1.0)

# # Initialize speech recognizer
# recognizer = sr.Recognizer()
# recognizer.dynamic_energy_threshold = False
# recognizer.energy_threshold = 100
# recognizer.pause_threshold = 1.0


# # Function to speak and display messages
# def speak(text):
#     print("Assistant:", text)
#     engine.stop()
#     engine.say(text)
#     engine.runAndWait()


# # Main voice assistant
# def voice_assistant():

#     speak("Hello! I am your Voice Assistant.")
#     speak("You can ask me for the time or date.")
#     speak("Say exit to close the assistant.")

#     while True:
#         try:
#             with sr.Microphone(device_index=1) as source:

#                 print("\nListening...")

#                 audio = recognizer.listen(
#                     source,
#                     timeout=15,
#                     phrase_time_limit=6
#                 )

#             print("Recognizing your voice...")

#             command = recognizer.recognize_google(
#                 audio,
#                 language="en-IN"
#             ).lower()

#             print("You:", command)

#             # Time command
#             if "time" in command:
#                 current_time = datetime.datetime.now()
#                 response = "The current time is " + current_time.strftime("%I:%M %p")
#                 speak(response)

#             # Date command
#             elif "date" in command or "today" in command:
#                 today = datetime.date.today()
#                 response = "Today's date is " + today.strftime("%B %d, %Y")
#                 speak(response)

#             # Exit command
#             elif "exit" in command or "stop" in command:
#                 speak("Goodbye!")
#                 break

#             # Unknown command
#             else:
#                 speak("Sorry, I did not understand that command.")

#         except sr.WaitTimeoutError:
#             print("No speech detected. Please try again.")

#         except sr.UnknownValueError:
#             speak("Sorry, I could not understand your voice.")

#         except sr.RequestError:
#             speak("Speech recognition service is unavailable. Check your internet connection.")

#         except OSError as error:
#             print("Microphone error:", error)
#             break


# # Run the assistant
# if __name__ == "__main__":
#     voice_assistant()





# import datetime
# import speech_recognition as sr
# import pyttsx3

# # Initialize text-to-speech engine
# engine = pyttsx3.init('sapi5')
# engine.setProperty("rate", 160)
# engine.setProperty("volume", 1.0)

# # Initialize speech recognizer
# recognizer = sr.Recognizer()
# recognizer.dynamic_energy_threshold = False
# recognizer.energy_threshold = 100
# recognizer.pause_threshold = 1.0


# # Function to speak and display messages
# def speak(text):
#     print("Assistant:", text)

#     try:
#         engine.stop()
#         engine.say(text)
#         engine.runAndWait()
#     except Exception as error:
#         print("Speech output error:", error)


# # Main voice assistant
# def voice_assistant():

#     speak("Hello! I am your Voice Assistant.")
#     speak("You can ask me for the time or date.")
#     speak("Say exit to close the assistant.")

#     while True:
#         try:
#             with sr.Microphone(device_index=1) as source:

#                 print("\nListening...")

#                 audio = recognizer.listen(
#                     source,
#                     timeout=15,
#                     phrase_time_limit=6
#                 )

#             print("Recognizing your voice...")

#             command = recognizer.recognize_google(
#                 audio,
#                 language="en-IN"
#             ).lower()

#             print("You:", command)

#             # Time command
#             if "time" in command:
#                 current_time = datetime.datetime.now()
#                 response = "The current time is " + current_time.strftime("%I:%M %p")
#                 speak(response)

#             # Date command
#             elif "date" in command or "today" in command:
#                 today = datetime.date.today()
#                 response = "Today's date is " + today.strftime("%B %d, %Y")
#                 speak(response)

#             # Exit command
#             elif "exit" in command or "stop" in command:
#                 speak("Goodbye!")
#                 break

#             # Unknown command
#             else:
#                 speak("Sorry, I did not understand that command.")

#         except sr.WaitTimeoutError:
#             print("No speech detected. Please try again.")

#         except sr.UnknownValueError:
#             speak("Sorry, I could not understand your voice.")

#         except sr.RequestError:
#             speak("Speech recognition service is unavailable. Check your internet connection.")

#         except OSError as error:
#             print("Microphone error:", error)
#             break


# # Run the assistant
# if __name__ == "__main__":
#     voice_assistant()




# import datetime
# import speech_recognition as sr
# import pyttsx3

# # Initialize speech recognizer
# recognizer = sr.Recognizer()
# recognizer.dynamic_energy_threshold = False
# recognizer.energy_threshold = 100
# recognizer.pause_threshold = 1.0


# # Function to speak and display messages
# def speak(text):
#     print("Assistant:", text)

#     try:
#         voice_engine = pyttsx3.init('sapi5')
#         voices = voice_engine.getProperty('voices')

#         voice_engine.setProperty('voice', voices[0].id)
#         voice_engine.setProperty('rate', 140)
#         voice_engine.setProperty('volume', 1.0)

#         voice_engine.say(text)
#         voice_engine.runAndWait()
#         voice_engine.stop()

#     except Exception as error:
#         print("Speech output error:", error)


# # Main voice assistant
# def voice_assistant():

#     speak("Hello! I am your Voice Assistant.")
#     speak("You can ask me for the time or date.")
#     speak("Say exit to close the assistant.")

#     while True:
#         try:
#             with sr.Microphone(device_index=1) as source:

#                 print("\nListening...")

#                 audio = recognizer.listen(
#                     source,
#                     timeout=15,
#                     phrase_time_limit=6
#                 )

#             print("Recognizing your voice...")

#             command = recognizer.recognize_google(
#                 audio,
#                 language="en-IN"
#             ).lower()

#             print("You:", command)

#             if "time" in command:
#                 current_time = datetime.datetime.now()
#                 response = "The current time is " + current_time.strftime("%I:%M %p")
#                 speak(response)

#             elif "date" in command or "today" in command:
#                 today = datetime.date.today()
#                 response = "Today's date is " + today.strftime("%B %d, %Y")
#                 speak(response)

#             elif "exit" in command or "stop" in command:
#                 speak("Goodbye!")
#                 break

#             else:
#                 speak("Sorry, I did not understand that command.")

#         except sr.WaitTimeoutError:
#             print("No speech detected. Please try again.")

#         except sr.UnknownValueError:
#             speak("Sorry, I could not understand your voice.")

#         except sr.RequestError:
#             speak("Speech recognition service is unavailable. Check your internet connection.")

#         except OSError as error:
#             print("Microphone error:", error)
#             break


# if __name__ == "__main__":
#     voice_assistant()


import datetime
import speech_recognition as sr
import pyttsx3
import webbrowser
from urllib.parse import quote_plus

# Initialize speech recognizer
recognizer = sr.Recognizer()
recognizer.dynamic_energy_threshold = False
recognizer.energy_threshold = 100
recognizer.pause_threshold = 1.0


# Function to speak and display messages
def speak(text):
    print("Assistant:", text)

    try:
        voice_engine = pyttsx3.init('sapi5')
        voices = voice_engine.getProperty('voices')
        voice_engine.setProperty('voice', voices[0].id)
        voice_engine.setProperty('rate', 140)
        voice_engine.setProperty('volume', 1.0)

        voice_engine.say(text)
        voice_engine.runAndWait()
        voice_engine.stop()

    except Exception as error:
        print("Speech output error:", error)


# Main voice assistant
def voice_assistant():

    speak("Hello! I am your Voice Assistant.")
    speak("You can ask for the time, date, or search the web.")
    speak("Say exit to close the assistant.")

    while True:
        try:
            with sr.Microphone(device_index=1) as source:

                print("\nListening...")
                audio = recognizer.listen(
                    source,
                    timeout=15,
                    phrase_time_limit=6
                )

            print("Recognizing your voice...")

            command = recognizer.recognize_google(
                audio,
                language="en-IN"
            ).lower()

            print("You:", command)

            # Time command
            if "time" in command:
                current_time = datetime.datetime.now()
                response = "The current time is " + current_time.strftime("%I:%M %p")
                speak(response)

            # Date command
            elif "date" in command or "today" in command:
                today = datetime.date.today()
                response = "Today's date is " + today.strftime("%B %d, %Y")
                speak(response)

            # Web search command
            elif command.startswith("search for "):
                topic = command.replace("search for ", "", 1).strip()

                if topic:
                    speak("Searching the web for " + topic)
                    webbrowser.open(
                        "https://www.google.com/search?q=" + quote_plus(topic)
                    )
                else:
                    speak("Please tell me what to search for.")

            elif command.startswith("search "):
                topic = command.replace("search ", "", 1).strip()

                if topic:
                    speak("Searching the web for " + topic)
                    webbrowser.open(
                        "https://www.google.com/search?q=" + quote_plus(topic)
                    )
                else:
                    speak("Please tell me what to search for.")

            # Greeting
            elif "hello" in command or command.startswith("hi"):
                speak("Hello! How can I help you?")

            # How are you
            elif "how are you" in command:
                speak("I am doing well. Thank you for asking!")

            # Assistant name
            elif "your name" in command or "who are you" in command:
                speak("I am your Python Voice Assistant.")

            # Thank you
            elif "thank you" in command or "thanks" in command:
                speak("You're welcome!")

            # Capabilities
            elif "what can you do" in command:
                speak("I can tell you the time and date, greet you, and search the web.")

            # Exit
            elif "exit" in command or "stop" in command:
                speak("Goodbye!")
                break

            else:
                speak("Sorry, I did not understand that command.")

        except sr.WaitTimeoutError:
            speak("I did not hear you. Please repeat.")

        except sr.UnknownValueError:
            speak("Sorry, I could not understand. Please repeat.")

        except sr.RequestError:
            speak("Speech recognition service is unavailable. Check your internet connection.")

        except OSError as error:
            print("Microphone error:", error)
            break


if __name__ == "__main__":
    voice_assistant()
