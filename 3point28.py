try:
    a = float(input('Insert a (1st number): '))
    b = float(input('Insert b (2nd number): '))
    c = float(input('Insert c (3rd number): '))

    print('Correct statements: ')

    
    if a>100 and b>100:
        print('A) Both a and b are greater than 100')

    if (a%2==0 and b%2==1) or (a%2==1 and b%2==0):
        print('Б) Only one number from a and b is even')

    if a>0 or b>0:
        print('B) At least one number out of a and b is positive')

    if a%3==0 and b%3==0 and c%3==0:
        print('Г) All 3 numbers are multiples of 3')
 
    if (b<50 or c<50 or a<50) and not (a<50 and b<50 or c<50):
        print('Д) Only one number out of three you have inserted is less than 50')

    if a<0 or b<0 or c<0:
        print('E) At least one number out of those three is negative')

except ValueError:
    print('You have inserted not a number!')