#UNFINISHED
print('A) x^2 - y^2 ≤ 0;', end=' ')
print('x=1 y=-1;', end = ' ')
if 1**2 - (-1)**2 <= 0:
    print('True')
else:
    print('False')

print('Б) (x≥2) or (y^2≠4);', end=' ')
print('x=2 y=-2;', end = ' ')
if (2>=2) or ((-2)**2!=4):
    print('True')
else:
    print('False')

print('B) (x≥0) and (y^2>4);', end=' ')
print('x=2 y=2;', end = ' ')
if (2>=0) and (2**2>4):
    print('True')
else:
    print('False')

print('Г) (x*y≠4) and (y>x);', end=' ')
print('x=1 y=2;', end = ' ')
if (1*2!=4) and (2>1):
    print('True')
else:
    print('False')

print('Д) (x*y≠0) or (y<x);', end=' ')
print('x=2 y=1;', end = ' ')
if (1*2!=0) or (1<2):
    print('True')
else:
    print('False')

print('E) (not (x*y<1)) and (y>x);', end=' ')
print('x=1 y=2;', end = ' ')
if (not(2*1<1)) and (2>1):
    print('True')
else:
    print('False')    

print('Ж) (not (x*y<0)) or (y>x);', end=' ')
print('x=2 y=1;', end = ' ')
if (not(1*2<0)) or (1>2):
    print('True')
else:
    print('False')  