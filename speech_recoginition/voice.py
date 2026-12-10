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
    r = sr.Recognizer() # To recoginize voice
    while True:
        with sr.Microphone() as source:
            print("Speak.....")
            audio=r.listen(source)
            
