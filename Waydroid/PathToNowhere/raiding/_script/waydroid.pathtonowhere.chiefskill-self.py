# assume it's max screen
# usage of any skill drags to current location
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
    currloc=mouse.get_location()
    mouse.select_area(randrange(x1,x2),randrange(y1,y2),currloc,currloc,1) 