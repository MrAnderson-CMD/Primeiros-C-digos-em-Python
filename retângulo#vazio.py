larg = int(input('digite a largura: '))
alt = int(input('digite a altura: '))
n = 1
p = 1
while n<=alt:     
    while (n==1 or n==alt) and p<=larg:
        print('#', end ='')
        p = p + 1
    n = n + 1
    p = 1
    print()
    while 1<n<alt and p<=larg:
        if 1<p<larg:
            print(' ', end='')
        else:
            print('#', end='')
        p = p + 1
    p = 1        
