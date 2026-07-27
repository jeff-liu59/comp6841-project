================
  INTRODUCTION
================
This program is a simple honest Keylogger designed for testing and educational purposes. Note that no programs are inserted into your computer unknowingly. The keylogger runs as a program in the terminal, and otherwise behaves as a malicious keylogger potentially would.

More information can be found in the project report.

This file provides walkthrough of the setup for the keylogger.


=================
  FUNCTIONALITY
=================
This keylogger supports three functions:
 1. OnPress Keyboard Logging: Steals key inputs as they are input to the keyboard
 2. Clipboard Stealing: Steals the contents of the clipboard at intervals, when updated
 3. Screen Capturing: Captures screenshots of the current screen at invervals

These three modes can each be turned on or off in param.py, by setting ONPRESS_CHECKER, CLIPBOARD_CHECKER and SCREEN_CAPTURE to True. If they are set as False, these operations will not be performed. 


=================
  DATA DELIVERY
=================
This keylogger supports two modes of data delivery:
 1. Email: Emails a zip file containing the log directly to your inbox
 2. Google Drive: Uploads a zip file containing the log to your google drive, and emails you a link to 
        the google drive.

Note that Email mode is limited by the 25mb attachment limit. When using Email mode, it is recommended that you disable the Screen Capturing operation, or select time parameters such that the system only takes around 5 screenshots per delivery loop.


==============
  LOOP TIMES
==============
To support Clipboard Stealing and Screen Capturing, this keylogger makes use of multithreaded loops. The durations of these loops can be adjusted by altering the SEND_LOOP_TIME, SCREEN_CAPTURE_LOOP_TIME and CLIPBOARD_LOOP_TIME parameters. 
 1. Send Loop Time: The duration of the loop that sends the current logs to the selected delivery method and  
        clears the current log folders. Recommended to be at least 60 seconds, but can easily go to 3600 to reduce spam.
 2. Screen Capture Loop Time: The duration of the loop that captures a screenshot of the user's screen. 
        Recommended to be at least 10 seconds, but if using Email mode, may need to be much higher to avoid files surpassing the upload limit of 25mb. 
 3. Clipboard Loop Time: The duration of the loop that checks for updates to the clipboard. Recommended to simply
        be 5 seconds regardless of other settings. 


===========================
  MODE SETUP: EMAIL MODE
===========================
 1. In param.py, set the desired operations to True, and the others to False. Note that at least 1 operation must
        be set to True for the program to run. Also set the loops to their desired durations.
 2. Set the EMAIL_MODE parameter to True, and the DRIVE_MODE parameter in param.py to False.
 3. Set the EMAIL parameter in param.py to your desired inbox. It is recommended that a new Gmail account is   
        created for this.
 4. In your Google Account, visit Security and Sign-In > 2-Step Authentication and turn on 2-Step Authentication.
        This is required to generate an App Password (see Step 5).
 5. Search for 'App Passwords', and visit the App Passwords page. Input a new name (e.g. 'keylogger_test'), and 
        generate a new App Password. The App Password should be 16 digits.
 6. Set the PASSWORD parameter in param.py to your App Password.


===========================
  MODE SETUP: DRIVE MODE
===========================
 1. Complete all steps in setup of Email Mode above. 
 2. Open Google Drive, and sign into the email input as the EMAIL parameter. Create a folder. This will be the 
        destination of the logs
 3. Open the created folder, and obtain the Folder ID from the URL. Note that the URL is in the format
        'https://drive.google.com/drive/u/folders/[FOLDER-ID]'. Set the FOLDER_ID parameter in Param.py to the Folder ID.
 4. Open Google Cloud Console [https://console.cloud.google.com] and sign into the same email. Sign up for a free
        subscription.
 5. Use the Search Bar, and look for 'Google Drive API'. Enable the Google Drive API on your account.
 6. From the sidebar, visit APIS & Services > Credentials. Create a new OAuth Client ID with any name. Download 
        the the JSON file, and name it 'credentials.JSON'. Put it into the Keylogger directory. 
 7. Use the Search Bar, and look for 'Audience'. Create a new test user, using the same Email where you created
        the Google Drive Folder.


==============
  HOW TO USE
==============
Although the scripts will attempt to install python before running, it is recommended that you install Python prior to running the scripts. Learn more from [https://www.python.org/downloads/].

After completing all setup for the desired modes, run the file with the suitable script. depending on what operating system you are on.
 - MACOS: Run ./run_mac.sh from the keylogger folder
 - WINOS: Run bash run_win.ps1 from the keylogger folder using Git Bash

Note that if you are in Drive mode, on first startup, the system will open a browser window and request a sign in. This is normal behaviour, and is required to setup a token and upload the logs to your google drive. 
