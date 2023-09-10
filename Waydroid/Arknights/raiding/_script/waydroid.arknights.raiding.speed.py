# x2 speed button
# assume 1920x1011

# Initial variables
import sys
WINDOW_NAME=window.get_active_title()
import re
DEVICE_PATTERN=re.compile(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\:\d{1,6})')
DEVICE=re.search(DEVICE_PATTERN,WINDOW_NAME).group()
WINDOW_PATTERN=re.compile(r'^Waydroid - Arknights - .* > (.*) - (.*)$')
MODE=re.match(WINDOW_PATTERN,WINDOW_NAME).group(1)
STAGEMODE=re.match(WINDOW_PATTERN,WINDOW_NAME).group(2)
from random import randrange


if MODE=="Raiding":
    match STAGEMODE:
        case "StandardKB":
            # range 1614,27 -> 1723,115
            x1=1614
            x2=1723
            y1=27
            y2=115
            system.exec_command('adb -s '+DEVICE+' shell input tap '+str(randrange(x1,x2))+' '+str(randrange(y1,y2)))
        case "AlternateKB":
            # range 1614,27 -> 1723,115
            x1=1614
            x2=1723
            y1=27
            y2=115
            system.exec_command('adb -s '+DEVICE+' shell input tap '+str(randrange(x1,x2))+' '+str(randrange(y1,y2)))
