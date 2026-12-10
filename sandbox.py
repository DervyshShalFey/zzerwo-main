a = float(input('Insert a (1st number): '))
b = float(input('Insert b (2nd number): '))
c = float(input('Insert c (3rd number): '))
if (b<50 or c<50 or a<50) and not (a<50 and b<50 and c<50):
    print('Д) Only one number out of three you have inserted is less than 50')