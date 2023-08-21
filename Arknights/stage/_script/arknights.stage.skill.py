# assume 1600x900
MODE=store.get_global_value("akmode")
STAGEMODE=store.get_global_value("akstagemode")
from random import randrange

if MODE==0:
    pass
elif MODE==1:
    if STAGEMODE==0:
        # range 1005,465 -> 1114,542
        x1=1005
        x2=1114
        y1=465
        y2=542
        system.exec_command("adb shell input tap "+str(randrange(x1,x2))+" "+str(randrange(y1,y2)))
    elif STAGEMODE==1:
        # range 989,464 -> 1083,533
        x1=989
        x2=1083
        y1=464
        y2=533
        system.exec_command("adb shell input tap "+str(randrange(x1,x2))+" "+str(randrange(y1,y2)))
