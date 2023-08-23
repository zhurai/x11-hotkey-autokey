# assume 1600x900
MODE=store.get_global_value("akmode")
STAGEMODE=store.get_global_value("akstagemode")
import re
PATTERN=re.compile(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\:\d{1,6})')
TITLE=window.get_active_title()
DEVICE=re.search(PATTERN,TITLE).group()
from random import randrange

if MODE==0:
    pass
elif MODE==1:
    if STAGEMODE==0:
        # range 1454,34 -> 1541,99
        x1=1454
        x2=1541
        y1=34
        y2=99
        system.exec_command('adb -s '+DEVICE+' shell input tap '+str(randrange(x1,x2))+' '+str(randrange(y1,y2)))
    elif STAGEMODE==1:
        # range 1454,34 -> 1541,99
        x1=1454
        x2=1541
        y1=34
        y2=99
        system.exec_command('adb -s '+DEVICE+' shell input tap '+str(randrange(x1,x2))+' '+str(randrange(y1,y2)))
