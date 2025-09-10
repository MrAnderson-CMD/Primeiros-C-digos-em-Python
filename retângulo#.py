larg = int(input('digite a largura: '))
alt = int(input ('digite a altura: '))
n = 1
p = 1

while n<=alt:
    while p<=larg:
       print('#', end="")
       p = p + 1
    n = n + 1
    print()
    p = 1
        