def repete(lista, i):
	w = i + 1	
	if lista[i] in lista[w:]:
		return True
	else:
		return False


def remove_repetidos(lista):
	lista1 = []
	i = 0
	for i in range(len(lista)):
		if repete(lista, i) == True:
			
		else:
			
	return sorted(lista1)

		






