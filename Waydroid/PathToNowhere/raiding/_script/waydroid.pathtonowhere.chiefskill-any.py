#Enter script code
DEVICE="192.168.7.10:5555"
from random import randrange
x1=2125
x2=2243
y1=862
y2=955
x3=1800
x4=2355
y3=670
y4=815
system.exec_command('adb -s '+DEVICE+' shell input touchscreen swipe '+str(randrange(x1,x2))+' '+str(randrange(y1,y2))+" "+str(randrange(x3,x4))+' '+str(randrange(y3,y4))+" 250")
