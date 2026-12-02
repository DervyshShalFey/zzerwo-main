X = False
Y = False
Z = True

if X or Y and not Z:
    print('A) True')
else:
    print('A) False')

if not X and not Y:
    print('Б) True')
else:
    print('Б) False')

if not (X and Z) or Y:
    print('B) True')
else:
    print('B) False')


if X and not Y or Z:
    print('Г) True')
else:
    print('Г) False')

if X and (not Y or Z):
    print('Д) True')
else:
    print('Д) False')

if X or (not (Y and Z)):
    print('E) True')
else:
    print('E) False')
