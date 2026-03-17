print("vuoi che calcoli il tuo BMI? ")
print("peso in kg? ")
peso = float(input())
print ("altezza in m? ")
altezza = float (input())


BMI = float (peso/(altezza*altezza))

if BMI < 18.5:
     print (f"Il tuo BMI e' {BMI:.1f}, sei sottopeso")
elif BMI < 25: 
     print (f"Il tuo BMI e' {BMI:.1f}, sei normopeso")
else:
     print (f"Il tuo BMI e' {BMI:.1f}, sei sovrappeso") 