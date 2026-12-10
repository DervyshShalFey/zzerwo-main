try:
    x = float(input('Insert x (1st number): '))
    y = float(input('Insert y (2nd number): '))
    z = float(input('Insert z (3rd number): '))

    print('Correct statements: ')

    
    if x%2==1 and y%2==1:
        print('A) Both x and y are odd')

    if (x<20 and y>=20) or (x>20 and y<=20):
        print('Б) Only one number out of x and y is less than 20')

    if x==0 or y==0:
        print('B) At least one number out of x and y is equal to zero')

    if x<0 and y<0 and z<0:
        print('Г) Each number you have inserted is negative')
 
    if (x%5==0 or y%5==0 or z%5==0) and not (x%5==0 and y%5==0 or z%5==0):
        print('Д) Only one number out of three you have inserted is a multiple of 5')

    if x>100 or y>100 or z>100:
        print('E) At least one number out of those three is greater than 100')

except ValueError:
    print('You have inserted not a number!')