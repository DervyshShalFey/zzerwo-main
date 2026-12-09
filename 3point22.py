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

    print('A) not (x or not y and z);', end=' ')
    if not (x or not y and z):
        print('True')
    else:
        print('False')

    print('Б) y or (x and not y or z); ', end=' ')
    if y or (x and not y or z):
        print('True')
    else:
        print('False')

    print('B) not (not x and y or z);', end=' ')
    if not (not x and y or z):
        print('True')
    else:
        print('False')
    
except Exception:
    print('Damn man, you can\'t read')