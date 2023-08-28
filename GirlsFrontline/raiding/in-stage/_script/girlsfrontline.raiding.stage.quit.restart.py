# assume 1280x720
# Terminate and Restart Mission button

MODE=store.get_global_value("gflmode")
import re
PATTERN=re.compile(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\:\d{1,6})')
TITLE=window.get_active_title()
DEVICE=re.search(PATTERN,TITLE).group()
from random import randrange

if MODE==0:
  pass
elif MODE==1:
  # range 419,470 -> 553,505
  x1=419
  x2=553
  y1=470
  y2=505
  system.exec_command('adb -s '+DEVICE+' shell input tap '+str(randrange(x1,x2))+' '+str(randrange(y1,y2)))
