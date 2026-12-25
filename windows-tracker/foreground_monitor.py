import win32gui
import win32process
import psutil
import time

previous_process = None

while True:

    try:

        # Get the foreground window
        hwnd = win32gui.GetForegroundWindow()

        # Get window title
        title = win32gui.GetWindowText(hwnd)

        # Get process ID associated with the window
        _, pid = win32process.GetWindowThreadProcessId(hwnd)

        # Get process name
        process = psutil.Process(pid)
        process_name = process.name()
        if previous_process != process_name:
            print("Application:", process_name)
            print("Window:", title)
            print("PID:", pid)
            print("------------------------")
        previous_process = process_name

        time.sleep(2)

    except (psutil.NoSuchProcess, psutil.AccessDenied):
        time.sleep(1)