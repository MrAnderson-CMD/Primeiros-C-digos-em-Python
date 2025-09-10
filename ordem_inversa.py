lista = []		
n = 1
while n != 0:
	n = int(input('Digite um número: '))
	lista.append(n)	
if n == 0:
	del lista[-1]
	for item in range(len(lista),0, -1):
		print (lista[item])
		
		




