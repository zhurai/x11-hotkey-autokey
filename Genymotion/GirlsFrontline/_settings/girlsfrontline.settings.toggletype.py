# Default, Farming, Raiding
import sys
WINDOW_NAME=window.get_active_title()
import re
DEVICE_PATTERN=re.compile(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\:\d{1,6})')
DEVICE=re.search(DEVICE_PATTERN,WINDOW_NAME).group()
INITIAL_PATTERN=re.compile(r'^Girls Frontline - Genymotion - .* - (Initial)$')
INITIAL=re.match(INITIAL_PATTERN,WINDOW_NAME)

if INITIAL is not None:
    # Initialization needed, do not do anything  
    sys.exit()

# Initialization not needed
WINDOW_PATTERN=re.compile(r'^Girls Frontline - Genymotion - .* - (.*)$')
MODE=re.match(WINDOW_PATTERN,WINDOW_NAME).group(1)

match MODE:
    case "Default":
        # To Mode=Farming 
        NEW_MODE="Farming"
        NEW_MODE_STR="Farming Type"
    case "Farming":
        # To Mode=Raiding 
        NEW_MODE="Raiding"
        NEW_MODE_STR="Raiding Type"
    case "Raiding":                                                       
        # To Mode=Default 
        NEW_MODE="Default"
        NEW_MODE_STR="No Type"

# Generate and update new Window Name 
NEW_WINDOW_NAME=system.exec_command("echo \""+WINDOW_NAME+"\" | sed -E 's|"+MODE+"|"+NEW_MODE+"|g'")
system.exec_command("xdotool search --name \""+WINDOW_NAME+"\" set_window --name \""+NEW_WINDOW_NAME+"\"")

# Display to user
system.exec_command("notify-send \"autokey-girlsfrontline\" \"Mode="+str(NEW_MODE)+"\n"+str(NEW_MODE_STR)+"\"")