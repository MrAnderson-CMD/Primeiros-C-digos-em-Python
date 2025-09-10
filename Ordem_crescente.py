num1 = int(input('Digite o primeiro número da ordem: '))
num2 = int(input('Digite o segundo número da ordem: '))
num3 = int(input('Digite o terceiro número da ordem: '))

if num1<num2 and num2<num3:
    print('crescente')
else:
    print('não está em ordem crescente')
    