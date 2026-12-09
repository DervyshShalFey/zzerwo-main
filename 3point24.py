try:
    x = input('Insert x: \'True\' or \'False\': ').strip(" ,.;:").capitalize()
    match x:
        case 'True': x=True
        case 'False': x=False
        case _: raise Exception

    y = input('Insert y: \'True\' or \'False\': ').strip(" ,.;:").capitalize()
    match y:
        case 'True': y=True
        case 'False': y=False
        case _: raise Exception

    z = input('Insert z: \'True\' or \'False\': ').strip(" ,.;:").capitalize()
    match y:
        case 'True': z=True
        case 'False': z=False
        case _: raise Exception

    print('A) not (y or not x and z) or z;', end=' ')
    if not (y or not x and z) or z:
        print('True')
    else:
        print('False')

    print('Б) x and not (not y or z) or y; ', end=' ')
    if y or (x and not y or z):
        print('True')
    else:
        print('False')

    print('B) not (x or y and z) or not x;', end=' ')
    if not (x or y and z) or not x:
        print('True')
    else:
        print('False')
    
except Exception:
    print('Damn man, you can\'t read')