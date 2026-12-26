import ctypes
import time

# Define LASTINPUTINFO structure
class LASTINPUTINFO(ctypes.Structure):
    _fields_ = [
        ("cbSize", ctypes.c_uint),
        ("dwTime", ctypes.c_uint)
    ]


def get_idle_time():

    last_input = LASTINPUTINFO()

    # Set structure size
    last_input.cbSize = ctypes.sizeof(LASTINPUTINFO)

    # Get last input information
    success = ctypes.windll.user32.GetLastInputInfo(
    ctypes.byref(last_input))

    if not success:
        raise ctypes.WinError()

    # Get current system tick count
    current_tick = ctypes.windll.kernel32.GetTickCount()

    # Calculate idle time in milliseconds
    idle_time = current_tick - last_input.dwTime

    # Convert milliseconds to seconds
    return idle_time / 1000


while True:

    idle = get_idle_time()

    print(f"Idle time: {idle:.2f} seconds")

    time.sleep(2)