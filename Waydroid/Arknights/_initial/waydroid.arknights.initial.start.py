WINDOW_NAME=window.get_active_title()
import re
DEVICE_PATTERN=re.compile(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\:\d{1,6})')
DEVICE=re.search(DEVICE_PATTERN,WINDOW_NAME).group()
STAGEMODE="StandardKB"
MODE="Default"

NEW_WINDOW_NAME=system.exec_command("echo \""+WINDOW_NAME+"\" | sed -E 's|- Initial| > "+MODE+" - "+STAGEMODE+"|g'")
system.exec_command("xdotool search --name \""+WINDOW_NAME+"\" set_window --name \""+NEW_WINDOW_NAME+"\"")