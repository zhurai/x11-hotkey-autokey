# Declare initial variables
MODE = store.get_global_value("gflmode")

# Preparation for getting the device ID
import re
PATTERN = re.compile(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\:\d{1,6})')
TITLE = window.get_active_title()
DEVICE = re.search(PATTERN,TITLE).group()

# Switch for MODE
match MODE:
  case None:
    store.set_global_value("gflmode",0)
    MODE=store.get_global_value("gflmode")
    MODE_STR = "Farming Type Layout"
  case 0:
    MODE_STR = "Farming Type Layout"
  case 1:
    MODE_STR = "Raiding Type Layout"

# Create payload and send to notify-send
payload = 'gflmode=' + str(MODE) + " (" + str(MODE_STR) + ')\n' + "device="+str(DEVICE)
system.exec_command('notify-send "autokey-girlsfrontline" "'+payload+'"')