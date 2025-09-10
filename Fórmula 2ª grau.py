coeficiente_a = float(input('Insira a:'))
coeficiente_b = float(input('Insira b:'))
coeficiente_c = float(input('Insira c:'))

delta = (coeficiente_b**2) - (4*coeficiente_a*coeficiente_c)

x1=((-coeficiente_b)+((delta)**(1/2)))/(2*coeficiente_a)
x2=((-coeficiente_b)-((delta)**(1/2)))/(2*coeficiente_a)

if delta == 0:
    print("a raiz desta equação é",x1)
    
if delta > 0:
    if x1<x2:
        print("as raízes da equação são",x1,"e",x2)
    else:
        print ("as raízes da equação são",x2,"e",x1)
    
if delta < 0:
    print("esta equação não possui raízes reais")
    