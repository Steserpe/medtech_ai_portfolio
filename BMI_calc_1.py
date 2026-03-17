print("Questo programma calcola l'indice BMI")

peso=float(input("Dimmi quanto pesi in kg "))
altezza=float(input("Dimmi quanto sei alto in m "))

BMI_index=float(peso/(altezza**2))

if BMI_index < 18.5: 
    print(f"Il tuo BMI e' pari a {BMI_index}. Sei sottopeso")
if BMI_index > 25:
    print (f"Il tuo BMI e' pari a {BMI_index}. Sei sovrappeso")
else: print(f"Il tuo BMI e' pari a {BMI_index}. Sei normopeso")