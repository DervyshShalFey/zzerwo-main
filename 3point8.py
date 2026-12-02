X = False
Y = True
Z = False

if X and not (Z or Y) or not Z:
    print('A) True')
else:
    print('A) False')

if not X or X and (Y or Z):
    print('Б) True')
else:
    print('Б) False')

if (X or Y and not Z) and Z:
    print('B) True')
else:
    print('B) False')
