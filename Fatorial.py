n = int(input('Digite o valor de n: '))

y = n 
fat = n * (y - 1)

if fat>0:
    while fat > 1 and (y - 1) > 1:
        y = y - 1
        fat = fat*(y - 1)
    print(fat)
elif fat == 0 and n == 0:
    print(1)
elif fat == 0 and n == 1:
    print(1)
   
    
      
       
   
   
    
  
    
 



     