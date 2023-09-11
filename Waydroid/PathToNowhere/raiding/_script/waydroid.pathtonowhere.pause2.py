# Pause Button Twice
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
from time import sleep

if MODE=="Raiding":
    x0=1890
    y0=28
    # range 1778,36 -> 1791,48
    x1=1778
    x2=1791
    y1=36
    y2=48
    # range2 1820,111 -> 1835,128
    x1s=1820
    x2s=1835
    y1s=111
    y2s=128
    #sleep(0.1)
    a=randrange(x1,x2)
    b=randrange(y1,y2)
    system.exec_command('adb -s '+DEVICE+' shell input tap '+str(a)+' '+str(b))
    system.exec_command('adb -s '+DEVICE+' shell input tap '+str(a)+' '+str(b))
    # not completely working right now