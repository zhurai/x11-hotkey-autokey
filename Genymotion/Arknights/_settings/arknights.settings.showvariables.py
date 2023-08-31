WINDOW_NAME=window.get_active_title()
import re
DEVICE_PATTERN=re.compile(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\:\d{1,6})')
DEVICE=re.search(DEVICE_PATTERN,WINDOW_NAME).group()
INITIAL_PATTERN=re.compile(r'^Arknights - Genymotion - .* - (Initial)$')
INITIAL=re.match(INITIAL_PATTERN,WINDOW_NAME)

if INITIAL is not None:
    # Initialization needed
    STAGEMODE="StandardKB"
    MODE="Default"
    NEW_WINDOW_NAME=system.exec_command("echo \""+WINDOW_NAME+"\" | sed -E 's|Initial|"+MODE+" - "+STAGEMODE+"|g'")
    system.exec_command("xdotool search --name \""+WINDOW_NAME+"\" set_window --name \""+NEW_WINDOW_NAME+"\"")
else:
    # Initialization not needed, just display current information
    WINDOW_PATTERN=re.compile(r'^Arknights - Genymotion - .* - (.*) - (.*)$')
    MODE=re.match(WINDOW_PATTERN,WINDOW_NAME).group(1)
    STAGEMODE=re.match(WINDOW_PATTERN,WINDOW_NAME).group(2)

match STAGEMODE:
    case "StandardKB":
        STAGEMODE_STR="Standard KB Layout"
    case "AlternateKB":
        STAGEMODE_STR="Alternate KB Layout"

match MODE:
    case "Default":
        MODE_STR="No Type"
    case "Farming":
        MODE_STR="Farming Type"
    case "Raiding":                                                       
        MODE_STR="Raiding Type"

payload='Mode='+str(MODE)+" ("+str(MODE_STR)+')\n'+'KBLayout='+str(STAGEMODE)+" ("+str(STAGEMODE_STR)+')\n'+"device="+str(DEVICE)
system.exec_command('notify-send "autokey-arknights" "'+payload+'"')