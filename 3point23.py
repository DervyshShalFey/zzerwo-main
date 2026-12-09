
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

    c = input('Insert c: \'True\' or \'False\': ').strip(" ,.;:").capitalize()
    match c:
        case 'True': c=True
        case 'False': c=False
        case _: raise Exception

    print('A)  not (a or not b and c) or c;', end=' ')
    if not (a or not b and c) or c:
        print('True')
    else:
        print('False')

    print('Б) not (a and not b or c) and b;', end=' ')
    if not (a and not b or c) and b:
        print('True')
    else:
        print('False')

    print('B) not (not a or b and c) or a;', end=' ')
    if not (not a or b and c) or a:
        print('True')
    else:
        print('False')
    
except Exception:
    print('Damn man, you can\'t read')