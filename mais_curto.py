def menor_nome(nomes):
	i = 0
	u = 0
	while i < len(nomes):
		fora = False
		while u < (len(nomes) - 1) and fora == False:
			menor_eleito = len(nomes[u].strip())
			if menor_eleito < len(nomes[i].strip()) and (nomes[i].strip()) != (nomes[u].strip()):
				fora = True
				guarda = u
				u = 0
			else:
				u = u + 1
				guarda = i	
		i = i + 1
	return (nomes[guarda].strip()).capitalize()	
		



	
		



		



	
	
	
