import smtplib, time, os, shutil, zipfile, pickle
from helpers import get_time

# Packages for Emailing. Is used by both Email and Drive Mode.
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email.mime.text import MIMEText
from email import encoders

# Packages for Drive Mode
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from google_auth_oauthlib.flow import InstalledAppFlow # type: ignore
from google.auth.transport.requests import Request

# Parameters
from param import EMAIL_MODE, DRIVE_MODE, EMAIL, PASSWORD, SCOPES, CREDENTIALS_FILE, TOKEN_FILE, FOLDER_ID, SEND_LOOP_TIME

# Global variables for storing names of the current directory for logs to be stored in, and
# the previous folder name
working_folder = 'default'
to_send = 'default'

# Setup directory to store current session data logs
def setup_dir():
    global working_folder
    working_folder = get_time()

    try:
        os.mkdir(working_folder)
    except FileExistsError:
        print("Main Directory already exists.")

    print(f"New Logs started from {working_folder}")

# Delivers the current logs.
# Then deletes the current working folder, and the zip file of the previous folder
def delete_dir():
    deliver_logs()

    if working_folder != 'default':
        try:
            shutil.rmtree(working_folder)
        except FileNotFoundError:
            pass

    if to_send != 'default':
        try:
            os.remove(to_send)
        except FileNotFoundError:
            pass

# Sends an email from an email address to the same email address.
def send_email(email, password, msg):
    with smtplib.SMTP('smtp.gmail.com', 587) as server:
        server.starttls()
        server.login(email, password)
        server.sendmail(email, email, msg.as_string())

# Checks for connection to Google Drive
# If connection exists, establishes connection with a one-time login
def get_drive_service():
    creds = None
    if os.path.exists(TOKEN_FILE):
        with open(TOKEN_FILE, 'rb') as f:
            creds = pickle.load(f)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_FILE, SCOPES)
            creds = flow.run_local_server(port=0)  # opens browser, one-time only
        with open(TOKEN_FILE, 'wb') as f:
            pickle.dump(creds, f)

    return build('drive', 'v3', credentials=creds)

# Uploads a file to the google drive
def upload_to_drive(filename):
    file_metadata = {'name': filename.split('/')[-1]}
    if FOLDER_ID:
        file_metadata['parents'] = [FOLDER_ID]

    media = MediaFileUpload(filename, resumable=True)
    uploaded_file = service.files().create(
        body=file_metadata,
        media_body=media,
        fields='id, webViewLink'
    ).execute()

    return uploaded_file['webViewLink']

# Compresses a folder into a zip file
def zip_folder(folder_path, output_path):
    with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as zipf:
        for root, dirs, files in os.walk(folder_path):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, folder_path)
                zipf.write(file_path, arcname)

# Adds an attachment to the msg of an email
def add_attachment(filename, msg):
    with open(filename, "rb") as f:
        attachment = MIMEBase('application', 'octet-stream')
        attachment.set_payload(f.read())
        encoders.encode_base64(attachment)
        attachment.add_header('Content-Disposition', f'attachment; filename={filename}')
        msg.attach(attachment)
    return msg

# Converts the currently active log folder into a zip file and deletes the folder.
# Creates a new folder for the other threads to save logs into.
# Delivers the logs depending on selected setting parameters.
def deliver_logs():
    msg = MIMEMultipart()

    msg['From'] = EMAIL 
    msg['To'] = EMAIL
    msg['Subject'] = f"Logs at {working_folder}"

    zip_folder(working_folder, f'{working_folder}.zip')

    shutil.rmtree(working_folder)

    to_send = f'{working_folder}.zip'
    setup_dir()

    print(f'Attempting to deliver logs from ' + to_send)

    if EMAIL_MODE:
        msg = add_attachment(to_send, msg)
        send_email(EMAIL, PASSWORD, msg)
    elif DRIVE_MODE:
        url = upload_to_drive(to_send)
        msg.attach(MIMEText(f'{url}', 'plain'))
        send_email(EMAIL, PASSWORD, msg)
    else:
        print('Please select a log reciever mode')

    os.remove(to_send)

    print(f'Successfully delivered logs from ' + to_send)

# Delivers logs to either email or google drive, depending on parameters
def deliver_logs_loop():
    global to_send
    setup_dir()

    while True:
        time.sleep(SEND_LOOP_TIME)
        deliver_logs()

# Runs the server service fetch
service = get_drive_service()