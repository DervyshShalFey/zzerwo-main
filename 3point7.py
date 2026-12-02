A = True
B = False
C = False

if not A and B:
    print('A) True')
else:
    print('A) False')

if A or not B:
    print('Б) True')
else:
    print('Б) False')

if A and B or C:
    print('B) True')
else:
    print('B) False')
