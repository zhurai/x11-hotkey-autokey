#Enter script code
# assume it's max screen
# usage of any skill does not matter what it drags to
from random import randrange
x1=1704
x2=1793
y1=775
y2=842

currloc=mouse.get_location()

mouse.select_area(randrange(x1,x2),randrange(y1,y2),currloc,currloc,1) 
