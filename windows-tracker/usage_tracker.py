def calculate_eligible_time(time_elapsed, prev_idle):
    return min(time_elapsed, max(0, 60 - prev_idle))

def update_usage(usage, process, eligible_time):
    if process is not None and eligible_time > 0:
        usage[process] = usage.get(process, 0) + eligible_time


