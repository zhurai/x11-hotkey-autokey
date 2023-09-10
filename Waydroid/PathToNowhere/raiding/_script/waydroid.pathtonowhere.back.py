# Initial variables
DEVICE="192.168.7.10:5555"
from random import randrange

x1=181
x2=240
y1=51
y2=105
system.exec_command('adb -s '+DEVICE+' shell input tap '+str(randrange(x1,x2))+' '+str(randrange(y1,y2)))
