A = True
B = False
C = False

if A or not (A and B) or C:
    print('A) True')
else:
    print('A) False')

if not A or A and (B or C):
    print('Б) True')
else:
    print('Б) False')

if (A or B and not C) and C:
    print('B) True')
else:
    print('B) False')
