import os
import shlex
quote = shlex.quote
import sqlite3
import struct
import subprocess
import time
import webbrowser
from playsound import playsound
import eel
import pvporcupine
import pyaudio
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from engine.command import speak
from engine.config import ASSISTANT_NAME
# Playing assiatnt sound function
import pywhatkit as kit
import pyautogui 
from engine.helper import extract_yt_term, remove_words
import pyautogui as autogui
from hugchat import hugchat
con = sqlite3.connect("jarvis.db")
cursor = con.cursor()


@eel.expose
def playAssistantSound():
    music_dir = "www\\assets\\audio\\click_sound.mp3"
    playsound(music_dir)

    
def openCommand(query):
    try:
        query = query.replace(ASSISTANT_NAME, "")
        query = query.replace("open", "")
        query = query.lower().strip()
        
        if not query:
            speak("Please tell me what to open.")
            return

        # Check system commands
        cursor.execute('SELECT path FROM sys_command WHERE name = ?', (query,))
        result = cursor.fetchone()
        if result:
            speak("Opening " + query)
            os.startfile(result[0])
            return

        # Check web commands
        cursor.execute('SELECT url FROM web_command WHERE name = ?', (query,))
        result = cursor.fetchone()
        if result:
            speak("Opening " + query)
            webbrowser.open(result[0])
            return

        # Attempt to open as general command
        speak("Opening " + query)
        os.system(f'start {query}')

    except Exception as e:
        speak("Something went wrong.")
        print("Error in openCommand:", e)

       

def PlayYoutube(query):
    search_term = extract_yt_term(query)
    if search_term:
        speak("Playing " + search_term + " on YouTube")
        kit.playonyt(search_term)
    else:
        speak("Sorry, I couldn't understand what you want.")

def hotword():
    porcupine = None
    paud = None
    audio_stream = None
    try:
        # Pre-trained keywords
        porcupine = pvporcupine.create(keywords=["jarvis", "alexa"])
        paud = pyaudio.PyAudio()
        audio_stream = paud.open(
            rate=porcupine.sample_rate,
            channels=1,
            format=pyaudio.paInt16,
            input=True,
            frames_per_buffer=porcupine.frame_length
        )

        print("Listening for hotword...")
        while True:
            keyword = audio_stream.read(porcupine.frame_length)
            keyword = struct.unpack_from("h" * porcupine.frame_length, keyword)

            # Process keyword from mic
            keyword_index = porcupine.process(keyword)

            # Check if the hotword is detected
            if keyword_index >= 0:
                print("Hotword detected!")
                # Mimic mic button behavior
                eel.playAssistantSound()
                eel.allCommands(1)  # Call the allCommands function
                break  # Exit the loop after detection

    except Exception as e:
        print(f"Error in hotword detection: {e}")
    finally:
        if porcupine is not None:
            porcupine.delete()
        if audio_stream is not None:
            audio_stream.close()
        if paud is not None:
            paud.terminate()


# Trigger the hotkey (Windows + J)
autogui.keyDown("win")
autogui.press("j")
time.sleep(0.5)
autogui.keyUp("win")


# find contacts
def findContact(query):
    
    words_to_remove = [ASSISTANT_NAME, 'make', 'a', 'to', 'phone', 'call', 'send', 'message', 'wahtsapp', 'video']
    query = remove_words(query, words_to_remove)

    try:
        query = query.strip().lower()
        cursor.execute("SELECT mobile_no FROM contacts WHERE LOWER(name) LIKE ? OR LOWER(name) LIKE ?", ('%' + query + '%', query + '%'))
        results = cursor.fetchall()
        print(results[0][0])
        mobile_number_str = str(results[0][0])

        if not mobile_number_str.startswith('+91'):
            mobile_number_str = '+91' + mobile_number_str

        return mobile_number_str, query
    except:
        speak('not exist in contacts')
        return 0, 0
    
def whatsApp(mobile_no, message, flag, name):
    

    if flag == 'message':
        target_tab = 12
        jarvis_message = "message send successfully to "+name

    elif flag == 'call':
        target_tab = 7
        message = ''
        jarvis_message = "calling to "+name

    else:
        target_tab = 6
        message = ''
        jarvis_message = "staring video call with "+name


    # Encode the message for URL
    encoded_message = quote(message)
    print(encoded_message)
    # Construct the URL
    whatsapp_url = f"whatsapp://send?phone={mobile_no}&text={encoded_message}"

    # Construct the full command
    full_command = f'start "" "{whatsapp_url}"'

    # Open WhatsApp with the constructed URL using cmd.exe
    subprocess.run(full_command, shell=True)
    time.sleep(5)
    subprocess.run(full_command, shell=True)
    
    pyautogui.hotkey('ctrl', 'f')

    for i in range(1, target_tab):
        pyautogui.hotkey('tab')

    pyautogui.hotkey('enter')
    speak(jarvis_message)

# chat bot 
def chatBot(query):
    user_input = query.lower()
    chatbot = hugchat.ChatBot(cookie_path="engine\cookies.json")
    id = chatbot.new_conversation()
    chatbot.change_conversation(id)
    response =  chatbot.chat(user_input)
    print(response)
    speak(response)
    return response