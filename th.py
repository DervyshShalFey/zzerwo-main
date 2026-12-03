
def th(x):
    if x == 1 or x%10==1 and x%100!=11:
        return f'{x}st number'
    elif x == 2 or x%10==2 and x%100!=12:
        return f'{x}nd number'
    elif x == 3 or x%10==3 and x%100!=13:
        return f'{x}rd number'
    else:
        return f'{x}th number'
def iseven(x):
    if x % 2 == 0:
        return 'even'
    else:
        return 'odd' 

def add_s(x, y):
    if x == 1 or x%10==1 and x%100!=11:
        return y
    else:
        y = y + 's'
        return y
    
print('Test: ')
print(th(11), th(12), th(1), th(33), th(101), th(111))