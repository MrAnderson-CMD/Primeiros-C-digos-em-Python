def delta (a, b, c):
 return b**2 - (4*a*c)

def raizes (a, b, c):
 x1 = (-b + (delta(a, b, c))**0.5)/2*a
 x2 = (-b - (delta(a, b, c))**0.5)/2*a
 if delta (a, b, c) == 0:
  return x1
 if delta (a, b, c) > 0:
  return x1, x2
 if delta (a, b, c) < 0:
  print('não há raízes reais')


 
