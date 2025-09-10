
def n_primos(n):
	p = 0
	w = 1
	prim = True
	while n>1:		
		while n>w and prim == True:
			w = w + 1
			if n%(w) == 0 and n!=w:
				prim = False
			if w == n:
				p = p + 1
		prim = True
		n = n - 1
		w = 1
	return p	 
