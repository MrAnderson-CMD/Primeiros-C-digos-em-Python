def imprime_matriz(matriz):
	for linha in matriz:
		for item in range(len(linha)):
			i = len(linha)
			if item<(i-1):
				print(linha[item], end=' ')
			else:
				print(linha[item])



			

