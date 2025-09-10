def soma_elementos(lista):
	for i in range(len(lista)):
                if lista[i] in lista:
                        y = lista[0] + lista[1]
                        del lista[0:2]
                y = y + lista[2]
                del lista[2]
        return y	 
