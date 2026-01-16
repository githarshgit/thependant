import speech_recognition as sr

# Initialize recognizer
r = sr.Recognizer()

# Use microphone as source
with sr.Microphone() as source:
    print("Adjusting for ambient noise... Please wait.")
    r.adjust_for_ambient_noise(source, duration=1)  # Calibrates energy threshold
    
    print("Say something!")
    audio = r.listen(source, timeout=5, phrase_time_limit=10)

# Recognize speech using Google Speech Recognition
try:
    text = r.recognize_google(audio, language='hi-IN')  # 'hi-IN' for Hindi
    print(f"You said: {text}")
except sr.UnknownValueError:
    print("Sorry, could not understand audio")
except sr.RequestError as e:
    print(f"Could not request results; {e}")
