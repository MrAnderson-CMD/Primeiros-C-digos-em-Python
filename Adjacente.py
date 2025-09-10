seq = int(input("Digite um número inteiro: "))

adjacente_igual = False
alg1 = 10 

while adjacente_igual == False and seq!=0:
    alg = seq%10
    seq = seq//10
    if alg == alg1:
        adjacente_igual = True        
    alg1 = seq%10
    seq = seq//10
    if alg == alg1:
        adjacente_igual = True

if adjacente_igual: 
    print("sim")  
else:
    print('não')         
        