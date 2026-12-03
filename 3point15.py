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

    print('A) not a or not b;', end=' ')
    if not a or not b:
        print('True')
    else:
        print('False')

    print('Б) a and (a or not b);', end=' ')
    if a and (a or not b):
        print('True')
    else:
        print('False')

    print('B)(not a or b) and b;', end=' ')
    if (not a or b) and b:
        print('True')
    else:
        print('False')
    
except Exception:
    print('Damn man, you can\'t read')