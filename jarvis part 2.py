import datetime
import re
import webbrowser

import pyjokes
import pywhatkit
import speech_recognition as sr
import wikipedia
import pyttsx3

listener = sr.Recognizer()
engine = pyttsx3.init()
engine.setProperty("rate", 200)

PHONE_PATTERN = re.compile(r"^\+[1-9]\d{7,14}$")


def talk(text):
    """Speak the given text aloud."""
    engine.say(text)
    engine.runAndWait()


def wish_me():
    """Greet the user based on the time of day."""
    hour = datetime.datetime.now().hour
    if hour < 12:
        talk("Good morning! Let's start the day with full energy.")
    elif hour < 18:
        talk("Good afternoon! Hope your day is going well.")
    else:
        talk("Good evening! Hope you had a productive day.")


def take_command():
    """Listen for a voice command and return recognized text or None."""
    try:
        with sr.Microphone() as source:
            print("Listening...")
            listener.adjust_for_ambient_noise(source, duration=0.5)
            audio = listener.listen(source, timeout=5, phrase_time_limit=8)
        command = listener.recognize_google(audio).lower().strip()
        print(f"You said: {command}\n")
        return command
    except sr.WaitTimeoutError:
        print("No speech detected. Please try again.")
    except sr.UnknownValueError:
        print("Could not understand audio.")
    except sr.RequestError as exc:
        print(f"Speech recognition service error: {exc}")
    except OSError as exc:
        print(f"Microphone error: {exc}")
    return None


def open_website(command):
    """Open a validated website address in the default browser."""
    raw_site = command.replace("open website", "", 1).strip()
    if not raw_site:
        talk("Please say the website name.")
        return

    candidate = raw_site.replace(" dot ", ".").replace(" ", "")
    if not candidate.startswith(("https://", "http://")):
        candidate = "https://" + candidate
    if not re.match(r"^https?://[A-Za-z0-9.-]+(?:\:[0-9]{1,5})?(?:/.*)?$", candidate):
        talk("That website address does not look valid.")
        return

    webbrowser.open(candidate)
    talk("Opening website.")


def send_whatsapp_message():
    """Schedule a WhatsApp message only after validating and confirming details."""
    talk("Please enter the recipient's phone number in the terminal, including country code.")
    phone = input("Recipient phone number (example: +911234567890): ").strip()
    if not PHONE_PATTERN.fullmatch(phone):
        talk("That phone number format is invalid. Message cancelled.")
        print("Use international format: plus sign followed by 8 to 15 digits.")
        return

    talk("Tell me the message.")
    message = take_command()
    if not message:
        talk("I could not capture the message. Cancelled.")
        return

    try:
        hour = int(input("Send hour (0-23): ").strip())
        minute = int(input("Send minute (0-59): ").strip())
    except ValueError:
        print("Hour and minute must be numbers. Message cancelled.")
        return

    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        print("Invalid time. Message cancelled.")
        return

    print("\nReview WhatsApp message")
    print(f"Recipient: {phone}")
    print(f"Message: {message}")
    print(f"Scheduled time: {hour:02d}:{minute:02d}")
    confirmation = input("Type SEND to open WhatsApp and schedule this message: ").strip()
    if confirmation != "SEND":
        print("Message cancelled.")
        return

    try:
        pywhatkit.sendwhatmsg(phone, message, hour, minute)
        talk("WhatsApp scheduling has been started.")
    except Exception as exc:
        print(f"Could not schedule WhatsApp message: {exc}")
        talk("Sorry, the message could not be scheduled.")


def run_jarvis():
    """Main function to continuously listen and execute commands."""
    wish_me()
    talk("How can I help you?")

    while True:
        command = take_command()
        if not command:
            continue

        try:
            if "time" in command:
                current_time = datetime.datetime.now().strftime("%I:%M %p")
                talk(f"The current time is {current_time}.")

            elif command.startswith("play "):
                song = command.removeprefix("play").strip()
                if song:
                    talk(f"Playing {song}.")
                    pywhatkit.playonyt(song)

            elif "tell me about" in command or command.startswith("search "):
                query = command.replace("tell me about", "", 1).replace("search", "", 1).strip()
                if not query:
                    talk("Please provide something to search for.")
                    continue
                try:
                    summary = wikipedia.summary(query, sentences=2)
                    talk(f"According to Wikipedia, {summary}")
                except wikipedia.exceptions.DisambiguationError:
                    talk("There are multiple results. Please be more specific.")
                except wikipedia.exceptions.PageError:
                    talk("No information found on Wikipedia.")

            elif "open website" in command:
                open_website(command)

            elif "whatsapp message" in command:
                send_whatsapp_message()

            elif "joke" in command:
                talk(pyjokes.get_joke())

            elif "youtube search" in command:
                query = command.replace("youtube search", "", 1).strip()
                if query:
                    from urllib.parse import quote_plus
                    webbrowser.open(f"https://www.youtube.com/results?search_query={quote_plus(query)}")
                    talk("Here are your YouTube search results.")

            elif "google search" in command:
                query = command.replace("google search", "", 1).strip()
                if query:
                    from urllib.parse import quote_plus
                    webbrowser.open(f"https://www.google.com/search?q={quote_plus(query)}")
                    talk("Here are your Google search results.")

            elif "exit" in command or "goodbye" in command:
                talk("Goodbye, have a nice day!")
                break

            else:
                talk("Sorry, I didn't understand. Can you repeat that?")
        except Exception as exc:
            print(f"Command failed: {exc}")
            talk("Sorry, that command could not be completed.")


if __name__ == "__main__":
    run_jarvis()
