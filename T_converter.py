print("Posso convertire la T da Celsius a Fahrenheit e Kelvin")
T_cels=float(input("Dammi la T in Celsius "))
T_fahr=float((T_cels*(9/5)+32))
T_kelv=float(T_cels + 273.15)

print(f"La Temperatura in Fahrenheit e' {T_fahr}, e in Kelvin e' {T_kelv}")
