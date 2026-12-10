#UNFINISHED
print('8 unknown planes. U don\'t know where they are! Insert coordinates!')
try:
    x = float(input('x: '))
    y = float(input('y: '))
    print('Have this point cought any plane?: ')
    if x<=-1 and y<=-2:
        z = 'Cought it!'
    else:
        z ='Didn\'t catch it:('
    print(f'A: {z}')

    if y>=1 or y<=-3:
        z = 'Cought it!'
    else:
        z ='Didn\'t catch it:('
    print(f'Б: {z}')

    if y>=1 or -4<=y<=-3:
        z = 'Cought it!'
    else:
        z ='Didn\'t catch it:('
    print(f'B: {z}')

    if -1<=x<1.5 and -0.5<=y<=1.5:
        z = 'Cought it!'
    else:
        z ='Didn\'t catch it:('
    print(f'Г: {z}')



    #                                                         ---2nd part---



    if (x>=2 and y>=0) or (x>=1 and y<=-1):
        z = 'Cought it!'
    else:
        z ='Didn\'t catch it:('
    print(f'Д: {z}')   

    if x>=2 and y>=1 or y<=-1.5:
        z = 'Cought it!'
    else:
        z ='Didn\'t catch it:('
    print(f'Е: {z}')   

    if x>=1 and x<=3 and y>=-2 and y<=-1:
        z = 'Cought it!'
    else:
        z ='Didn\'t catch it:('
    print(f'Ж: {z}')   

    if (x<2 and 0.5>=y>=1.5) or (x>=2):
        z = 'Cought it!'
    else:
        z ='Didn\'t catch it:('
    print(f'З: {z}')   

except ValueError:
    print('Invalid coordinates.')