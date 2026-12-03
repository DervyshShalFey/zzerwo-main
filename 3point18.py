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

    print('A) not (x and not y) or x', end=' ')
    if not (x and not y) or x:
        print('True')
    else:
        print('False')

    print('Б) y and not x or not y;', end=' ')
    if y and not x or not y:
        print('True')
    else:
        print('False')

    print('B) not y and not x or y;', end=' ')
    if not y and not x or y:
        print('True')
    else:
        print('False')
    
except Exception:
    print('Damn man, you can\'t read')