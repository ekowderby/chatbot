import pyttsx3

engine = pyttsx3.init()

import os

while True:
    user_input = input("Chatbot: Hello, how can I assist you? (Type 'open notepad' or 'shutdown'): ").lower()
    if "open notepad" in user_input:
        os.system("notepad")
    elif "shutdown" in user_input:
        os.system("shutdown /s /t 1")
    elif user_input in ["bye", "exit"]:
        print("Chatbot: Goodbye!")
        break
    else:import pyttsx3

    
    print("Chatbot: I don't understand that command.")