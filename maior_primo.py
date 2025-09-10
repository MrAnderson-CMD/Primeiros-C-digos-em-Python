def maior_primo(a):
 ant = 2
 while a!=ant:
  if a%ant==0:
   a=a-1
   ant = 2
  else:
   ant=ant+1
 return a

    
       
       
        
    
 



