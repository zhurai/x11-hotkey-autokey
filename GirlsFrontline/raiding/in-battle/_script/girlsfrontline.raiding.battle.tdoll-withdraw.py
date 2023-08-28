# assume 1280x720
# Withdraw a T-doll button

MODE=store.get_global_value("gflmode")
import re
PATTERN=re.compile(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\:\d{1,6})')
TITLE=window.get_active_title()
DEVICE=re.search(PATTERN,TITLE).group()
from random import randrange

if MODE==0:
  pass
elif MODE==1:
  # range 12,152 -> 202,201
  x1=12
  x2=202
  y1=152
  y2=201
  system.exec_command('adb -s '+DEVICE+' shell input tap '+str(randrange(x1,x2))+' '+str(randrange(y1,y2)))

