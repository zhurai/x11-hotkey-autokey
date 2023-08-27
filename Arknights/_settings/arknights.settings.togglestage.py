# 0 = Standard
# 1 = Alternate 1
STAGEMODE=store.get_global_value("akstagemode")

match STAGEMODE:
  case None:
    # To STAGEMODE 0
    STAGEMODE=0
    STAGEMODE_STR="Standard Keyboard Layout"
  case 0:
    # To STAGEMODE 1
    STAGEMODE=1
    STAGEMODE_STR="Alternate Keyboard Layout"
  case 1:
    # To STAGEMODE 0
    STAGEMODE=0
    STAGEMODE_STR="Standard Keyboard Layout"

store.set_global_value("akstagemode",int(STAGEMODE))
system.exec_command("notify-send \"autokey-arknights\" \"akstagemode="+str(STAGEMODE)+"\n"+str(STAGEMODE_STR)+"\"")
