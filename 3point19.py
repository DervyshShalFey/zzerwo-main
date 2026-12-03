try:
    a = input('Insert a: \'True\' or \'False\': ').strip(" ,.;:").capitalize()
    match a:
        case 'True': a=True
        case 'False': a=False
        case _: raise Exception

    b = input('Insert b: \'True\' or \'False\': ').strip(" ,.;:").capitalize()
    match b:
        case 'True': b=True
        case 'False': b=False
        case _: raise Exception

    print('A) not (not a and not b) and a;', end=' ')
    if not (not a and not b) and a:
        print('True')
    else:
        print('False')

    print('Б) not (not a or not b) or a;', end=' ')
    if not (not a or not b) or a:
        print('True')
    else:
        print('False')

    print('B) not (not a or not b) and b;', end=' ')
    if not (not a or not b) and b:
        print('True')
    else:
        print('False')
    
except Exception:
    print('Damn man, you can\'t read')