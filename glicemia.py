x = int(input("Qual e la tua glicemia?"))
y = float(x/18)

if x <= 99:
    print(f"Non sei diabetico. La tua glicemia e': {y} mmol/l")
elif 100 <= x < 200:
    print (f"Sei pre diabetico. La tua gliecemia e': {y} mmol/l")
else:
    print (f"Sei diabetico. La tua glicemia e': {y} mmol/l")