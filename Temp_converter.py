print ("Dammi una T in Celsius e ti restituisco T in Fahrenheit e Kelvin ")
T_celsius = float(input("T celsius?"))

T_fahr = float((T_celsius * (9.0/5.0)) + 32.0)
T_kelv = float(T_celsius + 273.15)

print ( "La Temperatura in Fahrenheit e Kelvin e' rispettivamente pari a ", T_fahr, T_kelv)
