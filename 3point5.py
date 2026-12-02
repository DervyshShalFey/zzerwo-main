A = True
B = False
C = False

if A or B and not C:
    print('A) True')
else:
    print('A) False')

if not A and not B:
    print('Б) True')
else:
    print('Б) False')

if not (A and C) or B:
    print('B) True')
else:
    print('B) False')


if A and not B or C:
    print('Г) True')
else:
    print('Г) False')

if A and (not B or C):
    print('Д) True')
else:
    print('Д) False')

if A or (not (B and C)):
    print('E) True')
else:
    print('E) False')
