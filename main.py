import os
import eel
from engine.features import *
from engine.command import *

def start():
    eel.init("www")  # Ensure this points to the folder containing your HTML/JS files
    os.system('start chrome --app="http://127.0.0.1:5501/index.html"')
    eel.start("index.html", mode=None, host='localhost', port=5501, block=True)