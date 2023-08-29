# assume 1600x900
# x2 speed button

# Initial variables
import sys
WINDOW_NAME=window.get_active_title()
import re
DEVICE_PATTERN=re.compile(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\:\d{1,6})')
DEVICE=re.search(DEVICE_PATTERN,WINDOW_NAME).group()
WINDOW_PATTERN=re.compile(r'^Arknights - Genymotion - .* - (.*) - (.*)$')
MODE=re.match(WINDOW_PATTERN,WINDOW_NAME).group(1)
STAGEMODE=re.match(WINDOW_PATTERN,WINDOW_NAME).group(2)
from random import randrange

if MODE=="Raiding":
    match STAGEMODE:
        case "StandardKB":
            # range 1327,34 -> 1420,99
            x1=1327
            x2=1420
            y1=34
            y2=99
            system.exec_command('adb -s '+DEVICE+' shell input tap '+str(randrange(x1,x2))+' '+str(randrange(y1,y2)))
        case "AlternateKB":
            # range 1327,34 -> 1420,99
            x1=1327
            x2=1420
            y1=34
            y2=99
            system.exec_command('adb -s '+DEVICE+' shell input tap '+str(randrange(x1,x2))+' '+str(randrange(y1,y2)))
