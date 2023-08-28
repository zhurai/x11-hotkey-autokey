# assume 1600x900
# Start next button

MODE=store.get_global_value("akmode")
STAGEMODE=store.get_global_value("akstagemode")
import re
PATTERN=re.compile(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\:\d{1,6})')
TITLE=window.get_active_title()
DEVICE=re.search(PATTERN,TITLE).group()

if MODE==0:
    system.exec_command('adb -s '+DEVICE+' shell input tap 1454 785')