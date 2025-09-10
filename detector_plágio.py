import re

def le_assinatura():
    '''A funcao le os valores dos tracos linguisticos do modelo e devolve uma assinatura a ser comparada com os textos fornecidos'''
    print("Bem-vindo ao detector automático de COH-PIAH.")
    print("Informe a assinatura típica de um aluno infectado:")

    wal = float(input("Entre o tamanho médio de palavra:"))
    ttr = float(input("Entre a relação Type-Token:"))
    hlr = float(input("Entre a Razão Hapax Legomana:"))
    sal = float(input("Entre o tamanho médio de sentença:"))
    sac = float(input("Entre a complexidade média da sentença:"))
    pal = float(input("Entre o tamanho medio de frase:"))

    return [wal, ttr, hlr, sal, sac, pal]

def le_textos():
    '''A funcao le todos os textos a serem comparados e devolve uma lista contendo cada texto como um elemento'''
    i = 1
    textos = []
    texto = input("Digite o texto " + str(i) +" (aperte enter para sair):")
    while texto:
        textos.append(texto)
        i += 1
        texto = input("Digite o texto " + str(i) +" (aperte enter para sair):")

    return textos

def separa_sentencas(texto):
    '''A funcao recebe um texto e devolve uma lista das sentencas dentro do texto'''
    sentencas = re.split(r'[.!?]+', texto)
    if sentencas[-1] == '':
        del sentencas[-1]
    return sentencas

def separa_frases(sentenca):
    '''A funcao recebe uma sentenca e devolve uma lista das frases dentro da sentenca'''
    return re.split(r'[,:;]+', sentenca)

def separa_palavras(frase):
    '''A funcao recebe uma frase e devolve uma lista das palavras dentro da frase'''
    return frase.split()

def n_palavras_unicas(lista_palavras):
    '''Essa funcao recebe uma lista de palavras e devolve o numero de palavras que aparecem uma unica vez'''
    freq = dict()
    unicas = 0
    for palavra in lista_palavras:
        p = palavra.lower()
        if p in freq:
            if freq[p] == 1:
                unicas -= 1
            freq[p] += 1
        else:
            freq[p] = 1
            unicas += 1

    return unicas

def n_palavras_diferentes(lista_palavras):
    '''Essa funcao recebe uma lista de palavras e devolve o numero de palavras diferentes utilizadas'''
    freq = dict()
    for palavra in lista_palavras:
        p = palavra.lower()
        if p in freq:
            freq[p] += 1
        else:
            freq[p] = 1

    return len(freq)

def compara_assinatura(as_a, as_b):
    '''IMPLEMENTAR. Essa funcao recebe duas assinaturas de texto e deve devolver o grau de similaridade nas assinaturas.'''
    i = 0
    modulo = 0
    while i <= 5:
        modulo += abs(as_a[i] - as_b[i])
        i = i + 1 
    similaridade = modulo/6
    return similaridade     

def calcula_assinatura(texto):
    '''IMPLEMENTAR. Essa funcao recebe um texto e deve devolver a assinatura do texto.'''
    def tamanho_medio(texto):  
        caracteres = contador(texto)[2][1]
        total_palavras = contador(texto)[2][0]
        tamanho_m =  caracteres / total_palavras
        return tamanho_m

    def type_token(texto):
        razao_palavras_diferentes = n_palavras_diferentes(contador(texto)[2][2])/(contador(texto)[2][0])
        return razao_palavras_diferentes

    def hapax_legomana(texto):
        razao_palavras_unicas = n_palavras_unicas (contador(texto)[2][2])/(contador(texto)[2][0])
        return razao_palavras_unicas

    def tamanho_medio_sentenca(texto):
        razao_tamanho_sentencas = (contador(texto)[0][1])/(contador(texto)[0][0])
        return razao_tamanho_sentencas
    
    def complexidade_sentenca(texto):
        razao_complexidade = (contador(texto)[1][0])/(contador(texto)[0][0])
        return razao_complexidade

    def tamanho_medio_frase(texto):
        razao_tamanho_frase = (contador(texto)[1][1])/(contador(texto)[1][0])
        return razao_tamanho_frase
        
    return [tamanho_medio(texto),type_token(texto),hapax_legomana(texto),tamanho_medio_sentenca(texto),complexidade_sentenca(texto),tamanho_medio_frase(texto)]

def avalia_textos(textos, ass_cp):
    '''IMPLEMENTAR. Essa funcao recebe uma lista de textos e uma assinatura ass_cp e deve devolver o numero (1 a n) do texto com maior probabilidade de ter sido infectado por COH-PIAH.'''
    lista_grau = []
    for cada_texto in textos:
        grau_similaridade = compara_assinatura(calcula_assinatura(cada_texto),ass_cp)
        lista_grau.append(grau_similaridade)
    lista_ordenada = sorted(lista_grau)
    menor_grau = lista_ordenada[0]
    for posicao in range(len(lista_grau[:])):
        if lista_grau[posicao] == menor_grau:
            x = posicao + 1
    print('O autor do texto', x,' está infectado com COH-PIAH')                
    return x


def contador(texto):
    x = 0
    x_quant = 0
    lista_palavras =[]
    w = 0
    w_quant = 0
    lista_frases = []
    q = 0
    q_quant = 0
    lista_sentencas = []
    
    for sent in separa_sentencas(texto):
        lista_sentencas.append(sent)
        q_quant = q_quant+ len(sent) 
        q = q + 1
        for fras in separa_frases(sent):
            lista_frases.append(fras)
            w_quant = w_quant + len(fras)
            w = w + 1 
            for palav in separa_palavras(fras):
                lista_palavras.append(palav)
                x_quant = x_quant + len (palav)
                x = x + 1
    conta = [[q,q_quant,lista_sentencas],[w,w_quant,lista_frases],[x,x_quant,lista_palavras]]
    return conta

assinatura = le_assinatura()
todos_textos = le_textos()
for text in todos_textos:
    ass_texto = calcula_assinatura(text)
    compara_assinatura(ass_texto, assinatura)
avalia_textos(todos_textos, assinatura)
