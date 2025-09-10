ano=801
a=ano%4==0
b=ano%100==0 
c=ano%400==0

x = (a==True and b==False and c==False) or (a==True and b==True and c==True)

print (x)

 