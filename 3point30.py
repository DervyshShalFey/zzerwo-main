try:
    a = int(input('Insert a whole number: '))
    print('A) Your number is a multiple of 2 or 3:', end=' ')
    if a%2==0 or a%3==0:
        print(True)
    else:
        print(False)
    print('A) Your number is not a multiple of 3 and its last numeral is 0:', end=' ')
    if a%3!=0 and a%10==0:
        print(True)
    else:
        print(False)    
except ValueError:
    print('You have inserted not a number!')