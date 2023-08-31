# assume 1280x720
# Auto-skill button

# Initial variables
import sys
WINDOW_NAME=window.get_active_title()
import re
DEVICE_PATTERN=re.compile(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\:\d{1,6})')
DEVICE=re.search(DEVICE_PATTERN,WINDOW_NAME).group()
WINDOW_PATTERN=re.compile(r'^Girls Frontline - Genymotion - .* - (.*)$')
MODE=re.match(WINDOW_PATTERN,WINDOW_NAME).group(1)
from random import randrange

if MODE != "Raiding":
    sys.exit()
else:
    # range 1169,84 -> 1265,158
    x1=1169
    x2=1265
    y1=84
    y2=158
    system.exec_command('adb -s '+DEVICE+' shell input tap '+str(randrange(x1,x2))+' '+str(randrange(y1,y2)))