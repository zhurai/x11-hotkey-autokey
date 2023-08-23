STAGEMODE=store.get_global_value("akstagemode")
MODE=store.get_global_value("akmode")
import re
PATTERN=re.compile(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\:\d{1,6})')
TITLE=window.get_active_title()
DEVICE=re.search(PATTERN,TITLE).group()

if STAGEMODE is None:
    store.set_global_value("akstagemode",0)
if MODE is None:
    store.set_global_value("akmode",0)

payload='akmod='+str(MODE)+' '+'akstagemode='+str(STAGEMODE)+' '+"device="+str(DEVICE)
system.exec_command('notify-send "autokey-arknights" "'+payload+'"')
