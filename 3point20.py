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

    print('A) not (not x or y) or not x;', end=' ')
    if not (not x or y) or not x:
        print('True')
    else:
        print('False')

    print('Б) not (not x and not y) and x; ', end=' ')
    if not (not x and not y) and x:
        print('True')
    else:
        print('False')

    print('B) not (x or not y) or not y;', end=' ')
    if not (x or not y) or not y:
        print('True')
    else:
        print('False')
    
except Exception:
    print('Damn man, you can\'t read')