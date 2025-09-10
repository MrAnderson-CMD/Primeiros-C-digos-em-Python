
def remove_repetidos(lista):
	lista1 = []
	for  item in range(len(lista)):
		if lista[item] not in lista[(item+1):]:
			lista1.append(lista[item])
	return sorted(lista1)

