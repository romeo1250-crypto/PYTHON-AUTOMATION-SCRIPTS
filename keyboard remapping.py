from pynput import keyboard

# Define your chaos map here
key_map = {
    'a': 'q',
    'b': 'n',
    'c': 'x',
    'd': 's',
    'e': 'w',
    'f': 'g',
    'g': 'f',
    'h': 'j',
    'i': 'o',
    'j': 'h',
    'k': 'l',
    'l': 'k',
    'm': 'b',
    'n': 'm',
    'o': 'i',
    'p': 'u',
    'q': 'a',
    'r': 'e',
    's': 'd',
    't': 'r',
    'u': 'p',
    'v': 'c',
    'w': 'e',
    'x': 'z',
    'y': 't',
    'z': 'x'
}

def on_press(key):
    try:
        k = key.char.lower()
        if k in key_map:
            fake_key = key_map[k]
            print(f"Pressed {k} → Sending {fake_key}")
            keyboard.Controller().press(fake_key)
            keyboard.Controller().release(fake_key)
            return False  # Block original key
    except AttributeError:
        pass  # Special keys like shift, ctrl, etc.

def on_release(key):
    if key == keyboard.Key.esc:
        return False  # Stop listener

with keyboard.Listener(on_press=on_press, on_release=on_release, suppress=True) as listener:
    listener.join()
