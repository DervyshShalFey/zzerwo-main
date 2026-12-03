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

    print('A) not (x or y);', end=' ')
    if not (x or y):
        print('True')
    else:
        print('False')

    print('Б) not x and y;', end=' ')
    if not x and y:
        print('True')
    else:
        print('False')

    print('B)x and not y;', end=' ')
    if x and not y:
        print('True')
    else:
        print('False')
    
except Exception:
    print('Damn man, you can\'t read')