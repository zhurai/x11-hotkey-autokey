WINDOW_NAME=window.get_active_title()
import re
DEVICE_PATTERN=re.compile(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\:\d{1,6})')
DEVICE=re.search(DEVICE_PATTERN,WINDOW_NAME).group()
WINDOW_PATTERN=re.compile(r'^Waydroid - PathToNowhere - .* > (.*)$')
MODE=re.match(WINDOW_PATTERN,WINDOW_NAME).group(1)

match MODE:
    case "Default":
        MODE_STR="No Type"
    case "Raiding":                                                       
        MODE_STR="Raiding Type"

payload='Mode='+str(MODE)+" ("+str(MODE_STR)+')\n'+"device="+str(DEVICE)
system.exec_command('notify-send "autokey-pathtonowhere" "'+payload+'"')