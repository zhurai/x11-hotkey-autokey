# Initial variables
DEVICE="192.168.7.10:5555"
from random import randrange

if MODE=="Raiding":
    x1=1940
    x2=2250
    y1=908
    y2=972
    system.exec_command('adb -s '+DEVICE+' shell input tap '+str(randrange(x1,x2))+' '+str(randrange(y1,y2)))
