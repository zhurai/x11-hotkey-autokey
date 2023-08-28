# Preparation for getting the device ID
import re
PATTERN = re.compile(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\:\d{1,6})')
TITLE = window.get_active_title()
DEVICE = re.search(PATTERN,TITLE).group()

# Create payload and send to notify-send
payload = "device="+str(DEVICE)
system.exec_command('notify-send "autokey-girlsfrontline" "'+payload+'"')