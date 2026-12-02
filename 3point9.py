X = True
Y = False
Z = False

if not X or not Y or not Z:
    print('A) True')
else:
    print('A) False')

if (not X or not Y) and (X or Y):
    print('Б) True')
else:
    print('Б) False')

if X and Y or X and Z or not Z:
    print('B) True')
else:
    print('B) False')
