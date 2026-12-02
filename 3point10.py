A = False
B = False
C = True

if (not A or not B) and not C:
    print('A) True')
else:
    print('A) False')

if (not A or not B) and (A or B):
    print('Б) True')
else:
    print('Б) False')

if A and B or A and C or not C:
    print('B) True')
else:
    print('B) False')
