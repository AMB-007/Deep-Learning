# text_to_voice
# ==================
'''
# text (how to convert it into voice)

# pyttsx3  (python text to speech)

# pip install pyttsx3
# pyttsx3.init()

# male(voice)
# ========================
# import pyttsx3 
# txt_s = pyttsx3.init() #class
# text = input("enter the text:")
# # say  - text into audio
# txt_s.say(text) #covertion
# txt_s.runAndWait()

'''

# female(voice)
# ========================
import pyttsx3
txt_s = pyttsx3.init()

voices = txt_s.getProperty('voices')

txt_s.setProperty('voice', voices[1].id) # female 
txt_s.setProperty('volume', 1.0) # volume 
txt_s.setProperty('rate', 200)
text = input("Enter the text: ")

txt_s.say(text)
txt_s.runAndWait()



