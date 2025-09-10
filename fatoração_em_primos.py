n = int(input('Digite um número'))
x = 1
i = 0

while x <= n//2:
	x = x + 1
	i = 0
	while n % x == 0:
		n = n / x
		i = i + 1
	if i > 0:
		print(x,'^',i)
		
