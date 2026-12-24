import psutil
count = 0
for process in psutil.process_iter(['pid', 'name']):

    try:
        if process.info['name'] == "chrome.exe":
            print(
                process.info['pid'],
                process.info['name']
            )
            count+=1

    except (psutil.NoSuchProcess,
            psutil.AccessDenied):
        pass

print(f"Total Number of Chrome Processes are: {count}")