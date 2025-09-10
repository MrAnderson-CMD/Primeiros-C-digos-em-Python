lista = []
num_inserido = 1
while num_inserido != 0:
	num_inserido = int(input('Digite uma sequência terminada em zero: '))
	lista.append(num_inserido) 
lista.reverse()
print(lista)