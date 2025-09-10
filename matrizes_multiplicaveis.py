def sao_multiplicaveis(m1, m2):
	i = 0
	for linha_m2 in m2:
		i = i + 1
		print(i)
	for linha_m1 in m1:
		j = 0
		for coluna_m1 in m1:
			j = j + 1
			print(j)	
	if i == j:
		return True
	else:
		return False		
