import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import classes


# =========================
# TEXT TO SPEECH
# =========================
def speak(text):
    print("Jarvis:", text)

    engine = pyttsx3.init("sapi5")

    engine.setProperty("rate", 150)
    engine.setProperty("volume", 1.0)

    voices = engine.getProperty("voices")

    if voices:
        engine.setProperty("voice", voices[0].id)

    engine.say(text)
    engine.runAndWait()
    engine.stop()


# =========================
# PROCESS COMMAND
# =========================
def process_command(command):

    command = command.lower().strip()

    print("Processing:", command)

    # -------------------------
    # OPEN GOOGLE
    # -------------------------
    if "open google" in command:

        speak("Opening Google")

        webbrowser.open(
            "https://www.google.com"
        )

    # -------------------------
    # OPEN FACEBOOK
    # -------------------------
    elif "open facebook" in command:

        speak("Opening Facebook")

        webbrowser.open(
            "https://www.facebook.com"
        )

    # -------------------------
    # OPEN YOUTUBE
    # -------------------------
    elif "open youtube" in command:

        speak("Opening YouTube")

        webbrowser.open(
            "https://www.youtube.com"
        )

    # -------------------------
    # OPEN LINKEDIN
    # -------------------------
    elif "open linkedin" in command:

        speak("Opening LinkedIn")

        webbrowser.open(
            "https://www.linkedin.com"
        )

    elif "hello" in command:
        speak("hello zabeen")
    

    # -------------------------
    # PLAY MUSIC
    # -------------------------
    elif command.startswith("play"):

        # Remove "play" from the command
        song = command.replace(
            "play",
            "",
            1
        ).strip()

        print("Song requested:", song)

        if song in musicLibrary.music:

            link = musicLibrary.music[song]

            speak("Playing " + song)

            webbrowser.open(link)

        else:

            speak(
                "Sorry, I don't have that song."
            )

            print(
                "Available songs:",
                list(musicLibrary.music.keys())
            )

    #===============classes======================
    elif command.startswith("class"):
       class_name = command.replace("class", "", 1).strip()
       print("class requested:", class_name)

    if class_name in classes.classes:   # access the dict inside module
        link = classes.classes[class_name]
        speak("Opening " + class_name)
        webbrowser.open(link)
    else:
        speak("Sorry, I don't have that class.")
        print("Available classes:", list(classes.classes.keys()))

# =========================
# MAIN PROGRAM
# =========================
if __name__ == "__main__":

    speak("Initializing Jarvis")

    recognizer = sr.Recognizer()

    while True:

        try:

            # =========================
            # LISTEN FOR WAKE WORD
            # =========================
            with sr.Microphone() as source:

                print("\nListening...")

                recognizer.adjust_for_ambient_noise(
                    source,
                    duration=0.5
                )

                audio = recognizer.listen(
                    source,
                    timeout=10
                )

            print("Recognizing...")

            # Convert voice to text
            word = recognizer.recognize_google(
                audio
            )

            print("You said:", word)

            # =========================
            # CHECK FOR JARVIS
            # =========================
            if "jarvis" in word.lower():

                speak("Ya")

                # =========================
                # LISTEN FOR COMMAND
                # =========================
                with sr.Microphone() as source:

                    print("Jarvis Active...")

                    recognizer.adjust_for_ambient_noise(
                        source,
                        duration=0.5
                    )

                    audio = recognizer.listen(
                        source,
                        timeout=10
                    )

                print(
                    "Recognizing command..."
                )

                command = recognizer.recognize_google(
                    audio
                )

                print(
                    "Command:",
                    command
                )

                # Process command
                process_command(command)

        # =========================
        # MICROPHONE TIMEOUT
        # =========================
        except sr.WaitTimeoutError:

            print(
                "Listening timed out."
            )

        # =========================
        # SPEECH NOT UNDERSTOOD
        # =========================
        except sr.UnknownValueError:

            print(
                "Could not understand audio."
            )

        # =========================
        # GOOGLE SPEECH ERROR
        # =========================
        except sr.RequestError as e:

            print(
                "Speech recognition service error:",
                e
            )

        # =========================
        # OTHER ERRORS
        # =========================
        except Exception as e:

            print(
                "Error:",
                e
            )