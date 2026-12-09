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

    print('A) not (x or y) and (not x or not z);', end=' ')
    if not (x or y) and (not x or not z):
        print('True')
    else:
        print('False')

    print('Б) not (not x and y) or (x and not z); ', end=' ')
    if not (not x and y) or (x and not z):
        print('True')
    else:
        print('False')

    print('B) x or not y and not (x or not z);', end=' ')
    if not (x or y and z) or not x:
        print('True')
    else:
        print('False')
    
except Exception:
    print('Damn man, you can\'t read')