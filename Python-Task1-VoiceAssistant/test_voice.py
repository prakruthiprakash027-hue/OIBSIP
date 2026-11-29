# import pyttsx3

# engine = pyttsx3.init('sapi5')
# engine.setProperty("rate", 150)
# engine.setProperty("volume", 1.0)

# print("Testing speech...")

# engine.say("Hello, this is the first message.")
# engine.runAndWait()

# engine.say("The current time is one thirty nine PM.")
# engine.runAndWait()

# engine.say("Goodbye!")
# engine.runAndWait()

# print("Test completed.")




# import pyttsx3

# engine = pyttsx3.init('sapi5')

# voices = engine.getProperty('voices')

# print("Available voices:")

# for i, voice in enumerate(voices):
#     print(i, voice.name)

# engine.setProperty("volume", 1.0)
# engine.setProperty("rate", 150)

# for voice in voices:
#     print("Testing voice:", voice.name)
#     engine.setProperty('voice', voice.id)
#     engine.say("Hello. This is a voice output test.")
#     engine.runAndWait()

# print("All voice tests completed.")




import pyttsx3

print("Initializing voice...")

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')

engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 140)
engine.setProperty('volume', 1.0)

print("Speaking now...")

engine.say("Hello, this is Microsoft David.")
engine.runAndWait()

print("Speech finished.")

input("Press Enter to close...")
