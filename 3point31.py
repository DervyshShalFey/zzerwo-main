try:
    n = int(input('Insert a whole number: '))
    print('A) Your number is a multiple of 5 or 7:', end=' ')
    if n%5==0 or n%7==0:
        print(True)
    else:
        print(False)
    print('A) Your number is a multiple of 4 and its last numeral is not a 0:', end=' ')
    if n%4==0 and n%10!=0:
        print(True)
    else:
        print(False)    
except ValueError:
    print('You have inserted not a number!')