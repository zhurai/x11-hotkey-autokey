# StandardKB, AlternateKB
import sys
WINDOW_NAME=window.get_active_title()
import re
DEVICE_PATTERN=re.compile(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\:\d{1,6})')
DEVICE=re.search(DEVICE_PATTERN,WINDOW_NAME).group()
WINDOW_PATTERN=re.compile(r'^Waydroid - Arknights - .* > (.*) - (.*)$')
MODE=re.match(WINDOW_PATTERN,WINDOW_NAME).group(1)
STAGEMODE=re.match(WINDOW_PATTERN,WINDOW_NAME).group(2)

match STAGEMODE:
    case "StandardKB":
        # To Mode=AlternateKB 
        NEW_STAGEMODE="AlternateKB"
        NEW_STAGEMODE_STR="Alternate Keyboard Layout"
    case "AlternateKB":
        # To Mode=StandardKB 
        NEW_STAGEMODE="StandardKB"
        NEW_STAGEMODE_STR="Standard Keyboard Layout"

# Generate and update new Window Name 
NEW_WINDOW_NAME=system.exec_command("echo \""+WINDOW_NAME+"\" | sed -E 's|"+STAGEMODE+"|"+NEW_STAGEMODE+"|g'")
system.exec_command("xdotool search --name \""+WINDOW_NAME+"\" set_window --name \""+NEW_WINDOW_NAME+"\"")

# Display to user
system.exec_command("notify-send \"autokey-arknights\" \"KBLayout="+str(NEW_STAGEMODE)+"\n"+str(NEW_STAGEMODE_STR)+"\"")