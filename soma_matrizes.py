def soma_matrizes(m1,m2):
	lista_soma = []
	lista = []
	i1 = len(m1)
	i2 = len(m2)
	j1 = len(m1[0])
	j2 = len(m2[0])
	if i1 == i2 and j1 == j2:
		for i in range(len(m1)):
			j = -1
			lista_soma = []
			while j < len(m1[0])-1:
				j = j + 1
				soma = m1[i][j] + m2[i][j]
				print('teste 1')
				lista_soma.append(soma)
				soma = 0
			lista.append(lista_soma)
		return lista
	else:
		return False
