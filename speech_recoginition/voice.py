# voice_to_text
# ===============
'''
Libraries
# pyaudio
# Speech_recoginition

pip install pyaudio
pip install SpeechRecognition

'''


import speech_recognition as sr

def speech_txt():
    r = sr.Recognizer()

    while True:
        with sr.Microphone() as source:
            print("Speak... (Say 'stop' to exit)")
            audio = r.listen(source)

            try:
                text = r.recognize_google(audio)
                
                if text.lower() == "stop":
                    print("Program stopped!")
                    break

                print("You said:", text)

            except sr.UnknownValueError:
                print("Could not understand. Try again.")

            except sr.RequestError:
                print("Internet connection error.")

speech_txt()





