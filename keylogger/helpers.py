from datetime import datetime

# Helper to get current time formatted
# Used to name folders and files
def get_time():
    return f"{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}"