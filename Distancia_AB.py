coord1_a = float(input('Digite a primeira coordenada de A: '))
coord2_a = float(input('Digite a segunda coordenada de A: '))
coord1_b = float(input('Digite a primeira coordenada de B: '))
coord2_b = float(input('Digite a segunda coordenada de B: '))

dist_ab = ((coord1_a - coord1_b)**2 + (coord2_a - coord2_b)**2)**0.5

if dist_ab >= 10:
    print('longe')
else:
    print('perto')