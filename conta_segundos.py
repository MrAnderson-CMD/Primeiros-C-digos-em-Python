total_seg = int(input("Por favor entre com o número de segundos que deseja converter: "))

dia = total_seg//(3600*24)
horas0 = total_seg%(3600*24)
horas = horas0//(3600)
minut0 = horas0%(3600)
minut = minut0//(60)
segund = minut0%(60)

print(dia,"dias,",horas,"horas,",minut,"minutos","e",segund,"segundos.")

