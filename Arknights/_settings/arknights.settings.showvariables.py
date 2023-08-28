STAGEMODE=store.get_global_value("akstagemode")
MODE=store.get_global_value("akmode")
import re
PATTERN=re.compile(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\:\d{1,6})')
TITLE=window.get_active_title()
DEVICE=re.search(PATTERN,TITLE).group()

match STAGEMODE:
  case None:
    store.set_global_value("akstagemode",0)
    STAGEMODE=store.get_global_value("akstagemode")
    STAGEMODE_STR="Standard Keyboard Layout"
  case 0:
    STAGEMODE_STR="Standard Keyboard Layout"
  case 1:
    STAGEMODE_STR="Alternate Keyboard Layout"

match MODE:
  case None:
    store.set_global_value("akmode",0)
    MODE=store.get_global_value("akmode")
    MODE_STR="Farming Type Layout"
  case 0:
    MODE_STR="Farming Type Layout"
  case 1:
    MODE_STR="Raiding Type Layout"

payload='akmode='+str(MODE)+" ("+str(MODE_STR)+')\n'+'akstagemode='+str(STAGEMODE)+" ("+str(STAGEMODE_STR)+')\n'+"device="+str(DEVICE)
system.exec_command('notify-send "autokey-arknights" "'+payload+'"')
