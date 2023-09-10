# Start next button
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

x1=1634
x2=1707
y1=882
y2=883
system.exec_command('adb -s '+DEVICE+' shell input tap '+str(randrange(x1,x2))+' '+str(randrange(y1,y2)))