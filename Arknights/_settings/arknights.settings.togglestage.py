# 0 = Type 1
# 1 = Type 2
STAGEMODE=store.get_global_value("akstagemode")
if STAGEMODE==0:
    store.set_global_value("akstagemode",0)
    system.exec_command("notify-send \"autokey-arknights\" \"akstagemode=1\"")
if STAGEMODE==1:
    store.set_global_value("akstagemode",0)
    system.exec_command("notify-send \"autokey-arknights\" \"akstagemode=0\"")
else:
    store.set_global_value("akstagemode",0)
    system.exec_command("notify-send \"autokey-arknights\" \"akstagemode=0\"")

