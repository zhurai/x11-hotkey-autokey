# assume 1280x720
# Party select manual fairy button (activate/deactivate fairy skill no matter the auto setting)

MODE=store.get_global_value("gflmode")
import re
PATTERN=re.compile(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\:\d{1,6})')
TITLE=window.get_active_title()
DEVICE=re.search(PATTERN,TITLE).group()
from random import randrange

if MODE==0:
  pass
elif MODE==1:
  # range 1175,393 -> 1247,409
  x1=10
  x2=141
  y1=574
  y2=606
  system.exec_command('adb -s '+DEVICE+' shell input tap '+str(randrange(x1,x2))+' '+str(randrange(y1,y2)))
