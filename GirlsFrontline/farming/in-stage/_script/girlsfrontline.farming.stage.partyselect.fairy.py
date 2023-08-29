# assume 1280x720
# Party selected manual fairy button (activate/deactivate fairy skill no matter the auto setting)

# Initial variables
import sys
WINDOW_NAME=window.get_active_title()
import re
DEVICE_PATTERN=re.compile(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\:\d{1,6})')
DEVICE=re.search(DEVICE_PATTERN,WINDOW_NAME).group()
WINDOW_PATTERN=re.compile(r'^Girls Frontline - Genymotion - .* - (.*)$')
MODE=re.match(WINDOW_PATTERN,WINDOW_NAME).group(1)
from random import randrange

if MODE != "Farming":
    sys.exit()
else:
    # range 1175,393 -> 1247,409
    x1=1175
    x2=1247
    y1=393
    y2=409
    system.exec_command('adb -s '+DEVICE+' shell input tap '+str(randrange(x1,x2))+' '+str(randrange(y1,y2)))
