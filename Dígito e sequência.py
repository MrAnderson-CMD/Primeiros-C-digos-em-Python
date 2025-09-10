seq= int(input('Digite um número inteiro: '))
soma = 0
while seq != 0:
    alg = seq%10
    seq = seq//10
    soma = soma + alg
print(soma)

 
