import win32gui
import win32process
import psutil
import logging


def get_foreground_process():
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
        return process_name

    except psutil.NoSuchProcess:
        logging.warning("Foreground process no longer exists")
        return None

    except psutil.AccessDenied:
        logging.warning("Access denied while retrieving process information")
        return None