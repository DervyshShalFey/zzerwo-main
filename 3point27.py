try:
    x = float(input('Insert x (1st number): '))
    y = float(input('Insert y (2nd number): '))

    print('Correct statements: ')

    
    if x>2 and y>3:
        print('A) x > 2 and y > 3')

    if x>1 or y>-2:
        print('Б) x > 1 or y > -2')

    if x>=0 and y<5:
        print('B) x ≥ 0 and y < 5')

    if x>3 or y<-1:
        print('Г) x > 3 or y < -1')
 
    if x>3 and y<10:
        print('Д) x > 3 and y < 10')

    if not x>2:
        print('E) not x > 2')

    if not x > 0 and x < 5:
        print('Ж) not x > 0 and x < 5')

    if 10 < x <= 20:
        print('З) 10 < x ≤ 20')

    if 0 < y <= 4 and x < 5:
        print('И) 0 < y ≤ 4 and x < 5')
except ValueError:
    print('You have inserted not a number!')