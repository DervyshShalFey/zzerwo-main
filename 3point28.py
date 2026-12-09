try:
    a = float(input('Insert a (1st number): '))
    b = float(input('Insert b (2nd number): '))
    c = float(input('Insert c (3rd number): '))

    print('Correct statements: ')

    
    if a>100 and b>100:
        print('A) Both a and b are more than 100')

    if (a%2==0 and b%2==1) or (a%2==1 and b%2==0):
        print('Б) Only one number from A and B is even')

    if a>0 or b>0:
        print('B) At least one number out of a and b is positive')

    if a%3==0 and b%3==0 and c%3==0:
        print('Г) All 3 numbers are multiples of 3')
 
    if x>3 and y<10:
        print('Д) Only one number out of three you have inserted is less than 50')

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