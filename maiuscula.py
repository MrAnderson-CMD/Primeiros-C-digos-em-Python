def maiusculas(frase):
	i = 0
	as_maiusculas = ''
	while i < len(frase):
		if 65 < ord(frase[i]) < 90:
			as_maiusculas += frase[i] 
		i+=1
	return as_maiusculas
		