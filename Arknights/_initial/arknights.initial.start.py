WINDOW_NAME=window.get_active_title()
NEW_WINDOW_NAME=system.exec_command('echo \"'+WINDOW_NAME+"\" | sed -E 's|\(.*?, .*?dpi\) ||g' | sed -E 's| - | |g' | awk -F\" \" '{ print $1,\"-\",$3,\"-\",$2,\"-\",\"Initial\"}'")
system.exec_command("xdotool search --name '^Arknights.*Genymotion$' set_window --name \""+NEW_WINDOW_NAME+"\"")
