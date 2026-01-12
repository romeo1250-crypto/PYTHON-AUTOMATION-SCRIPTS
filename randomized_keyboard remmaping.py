import random
from pynput import keyboard

from pynput.keyboard import Controller, Key

controller = Controller()

# All lowercase letters
keys = list("abcdefghijklmnopqrstuvwxyz")

def on_press(key):
    try:
        if hasattr(key, 'char') and key.char is not None:
            original = key.char.lower()
            if original in keys:
                random_key = random.choice(keys)
                print(f"{original} → {random_key}")
                controller.press(random_key)
                controller.release(random_key)
                return False  # Block original key
    except AttributeError:
        pass  # Ignore special keys

def on_release(key):
    if key == Key.esc:
        return False  # Stop listener

with keyboard.Listener(on_press=on_press, on_release=on_release, suppress=True) as listener:
    listener.join()
