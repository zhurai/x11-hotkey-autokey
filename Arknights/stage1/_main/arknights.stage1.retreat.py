# assume 1600x900
# range 721,252 -> 790,294
MODE=store.get_global_value("akmode")
STAGEMODE=store.get_global_value("akstagemode")
from random import randrange

if MODE==0:
    pass
elif MODE==1:
    if STAGEMODE==0:
        x1=721
        x2=790
        y1=252
        y2=294
        system.exec_command("adb shell input tap "+str(randrange(x1,x2))+" "+str(randrange(y1,y2)))
