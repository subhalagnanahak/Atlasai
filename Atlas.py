import speech_recognition as sr
import pyttsx3
import pywhatkit
import wikipedia
import pyjokes
import datetime

# Initialize the recognizer and text-to-speech engine
listener = sr.Recognizer()
engine = pyttsx3.init()

# Set female voice (optional)
voices = engine.getProperty('voices')
if len(voices) > 1:
    engine.setProperty('voice', voices[1].id)  # Female voice
else:
    engine.setProperty('voice', voices[0].id)  # Default voice

def talk(text):
    # Convert text to speech
    print("Atlas:", text)
    engine.say(text)
    engine.runAndWait()

def take_command():
    
    # Listen to user's voice and recognize the command
    command = ""
    try:
        with sr.Microphone() as source:
            print("Listening...")
            listener.adjust_for_ambient_noise(source)
            voice = listener.listen(source)
            command = listener.recognize_google(voice)
            command = command.lower()
            if 'atlas' in command:
                command = command.replace('atlas', '').strip()
            print("You said:", command)
    except sr.UnknownValueError:
        print("Sorry, I didn't understand that.")
    except sr.RequestError:
        print("Network error. Check your internet connection.")
    return command

def run_atlas():
    # Process the command and respond accordingly
    command = take_command()

    if 'play' in command:
        song = command.replace('play', '').strip()
        if song:
            talk("Playing " + song)
            pywhatkit.playonyt(song)
        else:
            talk("What song would you like to play?")

    elif 'time' in command:
        current_time = datetime.datetime.now().strftime('%I:%M %p')
        talk("The current time is " + current_time)

    elif 'who is' in command or 'who the heck is' in command:
        person = command.replace('who the heck is', '').replace('who is', '').strip()
        try:
            info = wikipedia.summary(person, 1)
            print(info)
            talk(info)
        except wikipedia.exceptions.DisambiguationError:
            talk("There are multiple results for that. Please be more specific.")
        except wikipedia.exceptions.PageError:
            talk("I couldn't find information on that person.")
        except Exception as e:
            talk("Sorry, I couldn't retrieve the information.")

    elif 'date' in command:
        talk("Sorry, I have a headache today.")

    elif 'are you single' in command:
        talk("I am in a relationship with Wi-Fi.")

    elif 'joke' in command:
        talk(pyjokes.get_joke())

    elif 'quit' in command or 'stop' in command:
        talk("Goodbye!")
        return False

    elif command != "":
        talk("Please say the command again.")

    else:
        pass  # No voice detected, ignore silently

    return True

# Run Atlas continuously
while True:
    if not run_atlas():
        break
