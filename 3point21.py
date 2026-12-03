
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

    print('A) not (a or not b and c);', end=' ')
    if not (a or not b and c):
        print('True')
    else:
        print('False')

    print('Б) a and not (b and or not c);', end=' ')
    if a and not (b and not c):
        print('True')
    else:
        print('False')

    print('B) not (not a or b and c);', end=' ')
    if not (not a or b and c):
        print('True')
    else:
        print('False')
    
except Exception:
    print('Damn man, you can\'t read')