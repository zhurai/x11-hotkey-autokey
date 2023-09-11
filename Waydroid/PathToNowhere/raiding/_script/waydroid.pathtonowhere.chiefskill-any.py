# back button
# assume 1920x1011

# Initial variables
import sys
WINDOW_NAME=window.get_active_title()
import re
DEVICE_PATTERN=re.compile(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\:\d{1,6})')
DEVICE=re.search(DEVICE_PATTERN,WINDOW_NAME).group()
WINDOW_PATTERN=re.compile(r'^Waydroid - PathToNowhere - .* > (.*)$')
MODE=re.match(WINDOW_PATTERN,WINDOW_NAME).group(1)
from random import randrange


if MODE=="Raiding":
    # range 1760,812 -> 1838,904
    x1=1760
    x2=1838
    y1=812
    y2=904
    # range2 1750,680 -> 1850,760
    x3=1750
    x4=1850
    y3=680
    y4=760

    system.exec_command('adb -s '+DEVICE+' shell input touchscreen swipe '+str(randrange(x1,x2))+' '+str(randrange(y1,y2))+" "+str(randrange(x3,x4))+' '+str(randrange(y3,y4))+" 250")
    mouse.click_relative_self(0,0,1)