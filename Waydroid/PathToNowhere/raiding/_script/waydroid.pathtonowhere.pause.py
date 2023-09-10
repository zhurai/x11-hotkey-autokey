# Initial variables
DEVICE="192.168.7.10:5555"
from random import randrange

x1=2152
x2=2217
y1=41
y2=100
system.exec_command('adb -s '+DEVICE+' shell input tap '+str(randrange(x1,x2))+' '+str(randrange(y1,y2)))
