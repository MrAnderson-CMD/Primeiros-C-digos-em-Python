def é_hipotenusa (n):
	i = 1
	j = 1
	hipot = False
	while 1<=j<n and n>1:
		while 1<=i<n and hipot == False:
			i = i + 1
			if n**2 == (i**2) + (j**2):
				hipot = True	
			else:
				n = n - 1
		j = j + 1
		i = 1		
	return n
