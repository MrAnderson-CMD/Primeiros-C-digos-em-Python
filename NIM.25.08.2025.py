
def partida ():
	n = int(input('Quantas peças? '))
	m = int(input('Limite de peças por jogada? '))
	placar1 = 0
	placar2 = 0
	fim_de_jogo = False
	if n % (m+1) == 0 :
		print('Você começa!')
		n = usuario_escolhe_jogada(n,m)
		while n != 0 and fim_de_jogo == False:
			n = computador_escolhe_jogada(n,m)
			if n == 0:
				fim_de_jogo = True
				print('Computador ganhou!')
				placar1 = placar1 + 1
			n = usuario_escolhe_jogada(n,m)
			if n == 0 and fim_de_jogo == False:
				fim_de_jogo = True
				print('Você ganhou!')
				placar2 = placar2 + 1						
	else:
		print ('Computador começa!')
		n = computador_escolhe_jogada(n,m)
		while n != 0 and fim_de_jogo == False:
			n = usuario_escolhe_jogada(n,m)
			if n == 0:
				fim_de_jogo = True
				print('Você ganhou!')
				placar2 = placar2 + 1
			n = computador_escolhe_jogada(n,m)
			if n == 0 and fim_de_jogo == False:
				fim_de_jogo = True
				print('Computador ganhou!')
				placar1 = placar1 + 1
	




def computador_escolhe_jogada (n,m):
	resto = n%(m+1)
	valor_retirado = resto
	if resto != 0:
		n = n - valor_retirado
		print ('O computador retirou',valor_retirado,'peças.')
	else:
		n = n - m
		print ('O computador retirou',m,'peças.')
	return n



def usuario_escolhe_jogada (n,m):
	valor_retirado = int(input('Quantas peças você vai tirar? '))
	if valor_retirado <= m:
		n = n - valor_retirado
		print('Você retirou',valor_retirado,'peças')
	if valor_retirado > m:
		print('Oops! Jogada inválida! Tente de novo.')
		valor_retirado = int(input('Quantas peças você vai tirar? '))
	return n




print('Bem-vindo ao jogo do NIM! Escolha:')
part = int(input('1 - para jogar uma partida isolada 2 - para jogar um campeonato'))
if part == 1:
	print('Você escolheu uma partida isolada')
	partida()
if part == 2:
	print('Você escolheu um campeonato')
	print()
	print ('*****Rodada 1*****')
	partida()
	print ('*****Rodada 2*****')
	partida()
	print ('*****Rodada 3*****')
	partida()