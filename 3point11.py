
print('A) x^2 + y^2 ≤ 4;', end=' ')
print('x=1 y=-1;', end = ' ')
if 1**2 + (-1)**2 <= 4:
    print('True')
else:
    print('False')

print('Б) (x≥0) or (y^2≠4);', end=' ')
print('x=1 y=2;', end = ' ')
if (1>=0) or (2**2!=4):
    print('True')
else:
    print('False')

print('B) (x≥0) and (y^2≠4);', end=' ')
print('x=1 y=2;', end = ' ')
if (1>=0) and (2**2!=4):
    print('True')
else:
    print('False')

print('Г) (x*y≠0) and (y>x);', end=' ')
print('x=2 y=1;', end = ' ')
if (1*2!=0) and (1>2):
    print('True')
else:
    print('False')

print('Д) (x*y≠0) or (y<x);', end=' ')
print('x=2 y=1;', end = ' ')
if (1*2!=0) or (1<2):
    print('True')
else:
    print('False')

print('E) (not (x*y<0)) and (y>x);', end=' ')
print('x=2 y=1;', end = ' ')
if (not(2*1<0)) and (1>2):
    print('True')
else:
    print('False')    

print('Ж) (not (x*y<0)) or (y>x);', end=' ')
print('x=1 y=2;', end = ' ')
if (not(2*1<0)) or (2>1):
    print('True')
else:
    print('False')  