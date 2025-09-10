prim = int(input('Digite um número inteiro: '))

num = 1
num_prim = True

while num != prim and num_prim == True:
    num = num + 1
    if prim%num == 0 and num<prim:
        num_prim = False
if num_prim == False or prim == 1:
    print('não primo')
else: 
    print('primo')        
        
    
    


    

   

        

   