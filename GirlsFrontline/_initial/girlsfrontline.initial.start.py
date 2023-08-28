WINDOW_NAME=window.get_active_title()
NEW_WINDOW_NAME=system.exec_command('echo \"'+WINDOW_NAME+"\" | sed -E 's|\(.*?, .*?dpi\) ||g' | sed -E 's| - | |g' | awk -F\" \" '{ print $1,$2,\"-\",$4,\"-\",$3,\"-\",\"Initial\"}'")
system.exec_command("xdotool search --name '^Girls Frontline.*Genymotion$' set_window --name \""+NEW_WINDOW_NAME+"\"")

