from foreground_monitor import get_foreground_process
from idle_detector import get_idle_time
import time

usage = {}
prev_time = time.monotonic()
prev_process = get_foreground_process()
prev_eligible = get_idle_time() <= 60

if __name__ == "__main__":
    while True:
        process = get_foreground_process()
        current_time = time.monotonic()
        time_elapsed = current_time - prev_time
        if prev_eligible:
            if prev_process is not None:
                if prev_process not in usage:
                    usage[prev_process] = time_elapsed
                else:
                    usage[prev_process] += time_elapsed

        prev_eligible = get_idle_time() <= 60
        prev_process = process
        prev_time = current_time

        print(usage)
        time.sleep(1)

