from foreground_monitor import get_foreground_process
from idle_detector import get_idle_time
import time

usage = {}
prev_time = time.monotonic()
prev_process = get_foreground_process()
prev_idle = get_idle_time()

if __name__ == "__main__":
    while True:
        current_idle = get_idle_time()
        process = get_foreground_process()
        current_time = time.monotonic()
        time_elapsed = current_time - prev_time
        eligible_time = min(time_elapsed, max(0, 60 - prev_idle))
        if prev_process is not None:
            if prev_process not in usage:
                usage[prev_process] = eligible_time
            else:
                usage[prev_process] += eligible_time

        prev_idle = current_idle
        prev_process = process
        prev_time = current_time

        print(usage)
        time.sleep(1)

