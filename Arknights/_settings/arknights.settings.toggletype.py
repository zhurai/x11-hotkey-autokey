# 0 = Farming
# 1 = Stage

MODE=store.get_global_value("akmode")
if MODE==0:
    store.set_global_value("akmode",1)
    system.exec_command("notify-send \"autokey-arknights\" \"akmode=1\"")
elif MODE==1:
    store.set_global_value("akmode",0)
    system.exec_command("notify-send \"autokey-arknights\" \"akmode=0\"")
else:
    store.set_global_value("akmode",0)
    system.exec_command("notify-send \"autokey-arknights\" \"akmode=0\"")
    
