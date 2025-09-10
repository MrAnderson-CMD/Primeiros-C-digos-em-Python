
def e_hipotenusa(r):
	hipo = r**2 
	l = r
	w = r







def soma_hipotenusa (n):
	x = 0
	while n != 0:
		h = e_hipotenusa(n)
		x = x + h
		n = n - 1	
	return  x

n = int(input('Digite o valor de n: '))
if n > 0:
	soma_hipotenusa(n)
else:
	print('Não é possível calcular hipotenusa')	
