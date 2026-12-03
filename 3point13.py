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

    print('A) not (a and b);', end=' ')
    if not (a and b):
        print('True')
    else:
        print('False')

    print('Б) not a or b;', end=' ')
    if not a or b:
        print('True')
    else:
        print('False')

    print('B)a or not b;', end=' ')
    if a or not b:
        print('True')
    else:
        print('False')
    
except Exception:
    print('Damn man, you can\'t read')