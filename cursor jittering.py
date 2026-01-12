python
import pyautogui
import time

try:
    while True:
        pyautogui.moveRel(5, 0, duration=0.1)
        pyautogui.moveRel(-5, 0, duration=0.1)
except KeyboardInterrupt:
    print("Stopped.")