
class Triangulo():
	def __init__(self,a,b,c):
		self.lado_a = a 
		self.lado_b = b
		self.lado_c = c

	def perimetro(self):
		peri = self.lado_a+self.lado_b+self.lado_c
		return peri	

        
if __name__ =='__main__':
	t = Triangulo(1,2,3)
	t.a
	print(t.perimetro())
