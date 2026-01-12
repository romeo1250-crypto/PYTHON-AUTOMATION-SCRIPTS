import time
import winsound
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

# Set system volume to 100%
devices = AudioUtilities.GetSpeakers()
interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
volume = cast(interface, POINTER(IAudioEndpointVolume))
volume.SetMasterVolumeLevelScalar(1.0, None)  # 1.0 = 100%

# Beep loop
try:
    while True:
        winsound.Beep(3000, 200)  # 3000 Hz for 200 ms
        time.sleep(0.1)
except KeyboardInterrupt:
    print("Beep stopped.")

