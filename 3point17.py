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

    print('A) not a and not b or a;', end=' ')
    if not a and not b or a:
        print('True')
    else:
        print('False')

    print('Б) b or not a and not b;', end=' ')
    if b or not a and not b:
        print('True')
    else:
        print('False')

    print('B) b and not (a and not b);', end=' ')
    if b and not (a and not b):
        print('True')
    else:
        print('False')
    
except Exception:
    print('Damn man, you can\'t read')