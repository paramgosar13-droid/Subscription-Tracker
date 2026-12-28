from foreground_monitor import get_foreground_process
from idle_detector import get_idle_time
from usage_tracker import calculate_eligible_time, update_usage
import time

if __name__ == "__main__":
    usage = {}
    prev_idle = get_idle_time()
    prev_process = get_foreground_process()
    prev_time = time.monotonic()

    while True:
        current_idle = get_idle_time()
        process = get_foreground_process()
        current_time = time.monotonic()
        time_elapsed = current_time - prev_time
        eligible_time = calculate_eligible_time(time_elapsed, prev_idle)
        update_usage(usage,prev_process, eligible_time)

        prev_time = current_time
        prev_idle = current_idle
        prev_process = process
        print(usage)
        time.sleep(1)