# 0 = Farming
# 1 = Raiding
MODE=store.get_global_value("akmode")

match MODE:
  case None:
    # To MODE 0
    MODE=0
    MODE_STR="Farming Type Layout"
  case 0:
    # To MODE 1
    MODE=1
    MODE_STR="Raiding Type Layout"
  case 1:
    # To MODE 0
    MODE=0
    MODE_STR="Farming Type Layout"

store.set_global_value("akmode",int(MODE))
system.exec_command("notify-send \"autokey-arknights\" \"akmode="+str(MODE)+"\n"+str(MODE_STR)+"\"")
