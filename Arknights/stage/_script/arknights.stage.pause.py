# assume 1600x900
MODE=store.get_global_value("akmode")
STAGEMODE=store.get_global_value("akstagemode")
from random import randrange

if MODE==0:
    pass
elif MODE==1:
    if STAGEMODE==0:
        # range 1454,34 -> 1541,99
        x1=1454
        x2=1541
        y1=34
        y2=99
        system.exec_command("adb shell input tap "+str(randrange(x1,x2))+" "+str(randrange(y1,y2)))
    elif STAGEMODE==1:
        # range 1454,34 -> 1541,99
        x1=1454
        x2=1541
        y1=34
        y2=99
        system.exec_command("adb shell input tap "+str(randrange(x1,x2))+" "+str(randrange(y1,y2)))
