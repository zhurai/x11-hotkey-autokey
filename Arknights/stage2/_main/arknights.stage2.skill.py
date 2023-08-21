# assume 1600x900
# range 989,464 -> 1083,533
MODE=store.get_global_value("akmode")
STAGEMODE=store.get_global_value("akstagemode")
from random import randrange

if MODE==0:
    pass
elif MODE==1:
    if STAGEMODE==1:
        x1=989
        x2=1083
        y1=464
        y2=533
        system.exec_command("adb shell input tap "+str(randrange(x1,x2))+" "+str(randrange(y1,y2)))
