def partida():
    n = int(input('Quantas peças? '))
    m = int(input('Limite de peças por jogada? '))
    if n % (m+1) == 0 and n > 0:
        print('Você começa!') 
        fim_jogo = False
        while n>0 and fim_jogo==False:
            if fim_jogo != True:
                jogada_usuario = usuario_escolhe_jogada(n,m)
                n = n - jogada_usuario
                if n>0:    
                    print ('Agora restam', n ,' peças no tabuleiro')
                if n == 0:
                    fim_jogo = True
                    print('Fim do jogo! Você ganhou!')
                    return 1
            if fim_jogo != True:       
                jogada_computador = computador_escolhe_jogada(n,m)
                n = n - jogada_computador
                if n>0:    
                    print ('Agora restam', n ,' peças no tabuleiro')
                if n == 0 and not(n<0):
                    fim_jogo = True
                    print('Fim do jogo! Computador ganhou!')
                    return 4
    else:
     print('Computador começa!') 
     fim_jogo = False 
     while n>0 and fim_jogo==False:
         if fim_jogo != True:
             jogada_computador = computador_escolhe_jogada(n,m)
             n = n - jogada_computador
             if n>0:    
                 print ('Agora restam', n ,' peças no tabuleiro')
             if n == 0:
                 fim_jogo = True
                 print('Fim do jogo! Computador ganhou!')
                 return 4
         if fim_jogo != True:
             jogada_usuario = usuario_escolhe_jogada(n,m)    
             n = n - jogada_usuario
             if n>0:    
                 print ('Agora restam', n ,' peças no tabuleiro')
             if n == 0:
                 fim_jogo = True
                 print('Fim do jogo! Você ganhou!')
                 return 1
   

def computador_escolhe_jogada(n, m):
    if n % (m+1) != 0:
        comp_tir = n % (m+1)
        print('O computador tirou', comp_tir, 'peças')
    else:
        comp_tir = m
        print('O computador tirou', m, 'peças')
    return comp_tir


def usuario_escolhe_jogada(n, m):
    peças_usu = int(input('Quantas peças você vai tirar? '))
    passagem = True
    while passagem == True:
        if peças_usu > m:
            print('Oops! Jogada inválida! Tente de novo.')
            peças_usu = int(input('Quantas peças você vai tirar? '))
        if peças_usu <= m:
            print('Você tirou', peças_usu, 'peças')
            passagem = False
    return peças_usu


    
def campeonato():
    plac_computador = 0
    plac_usuario = 0
    print('Rodada 1')
    num_placar = partida()
    if num_placar % 4 == 0:
        plac_computador = 1 + plac_computador
        plac_usuario = 0 + plac_usuario 
    if num_placar < 4:
        plac_computador = 0 + plac_computador
        plac_usuario = 1 + plac_usuario      
    print('Rodada 2')
    num_placar = partida()
    if num_placar % 4 == 0:
        plac_computador = 1 + plac_computador
        plac_usuario = 0 + plac_usuario 
    if num_placar < 4:
        plac_computador = 0 + plac_computador
        plac_usuario = 1 + plac_usuario   
    print('Rodada 3')
    num_placar = partida()
    if num_placar % 4 == 0:
        plac_computador = 1 + plac_computador
        plac_usuario = 0 + plac_usuario 
    if num_placar < 4:
        plac_computador = 0 + plac_computador
        plac_usuario = 1 + plac_usuario 
    print('Final do campeonato!')    
    print('Placar: Você', plac_usuario,' X ',plac_computador, 'Computador' )
      
    
print('Bem-vindo ao jogo do NIM! Escolha: ')    
print('1 - para jogar uma partida isolada')
print('2 - para jogar um campeonato')
x = int(input())
if x == 1:
    print('Você escolheu partida')
    partida()
if x == 2:
    print('Você escolheu um campeonato ')
    campeonato ()
    
    
    
    