# assume 1600x900
# range 730,269 -> 788,304
MODE=store.get_global_value("akmode")
STAGEMODE=store.get_global_value("akstagemode")
from random import randrange

if MODE==0:
    pass
elif MODE==1:
    if STAGEMODE==1:
        x1=730
        x2=788
        y1=269
        y2=304
        system.exec_command("adb shell input tap "+str(randrange(x1,x2))+" "+str(randrange(y1,y2)))
