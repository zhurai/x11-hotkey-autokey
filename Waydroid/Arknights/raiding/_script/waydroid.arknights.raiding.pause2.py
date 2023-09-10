# Pause button x2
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
            # range 1761,27 -> 1856,118
            x1=1761
            x2=1856
            y1=27
            y2=118
            # range2 1756,61 -> 1854,151
            x1s=1756
            x2s=1854
            y1s=61
            y2s=151
            mouse.click_absolute(randrange(x1s,x2s),randrange(y1s,y2s),1)
            system.exec_command('adb -s '+DEVICE+' shell input tap '+str(randrange(x1,x2))+' '+str(randrange(y1,y2)))
        case "AlternateKB":
            # range 1761,27 -> 1856,118
            x1=1761
            x2=1856
            y1=27
            y2=118
            # range2 1756,61 -> 1854,151
            x1s=1756
            x2s=1854
            y1s=61
            y2s=151
            mouse.click_absolute(randrange(x1s,x2s),randrange(y1s,y2s),1)
            system.exec_command('adb -s '+DEVICE+' shell input tap '+str(randrange(x1,x2))+' '+str(randrange(y1,y2)))