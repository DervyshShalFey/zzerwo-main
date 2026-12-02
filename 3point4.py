X = True
Y = True
Z = False

if not X and Y:
    print('A) True')
else:
    print('A) False')

if X or not Y:
    print('Б) True')
else:
    print('Б) False')

if X or Y and Z:
    print('B) True')
else:
    print('B) False')
