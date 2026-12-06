#Para ejecutar en consola

#1:
edad = int(input("Ingresa tu edad:"))
mensaje = "Mayor de edad" if edad >= 18 else "Menor de edad"
print(mensaje)

#2:
numero = float(input("Ingresa un número: "))
resultado = "Positivo" if numero >= 0 else "Negativo"
print(resultado)

#3:
nota = float(input("Ingresa tu nota: "))
resultado = "Aprobado" if nota >= 3.0 else "Reprobado"
print(resultado)

#4:
numero = int(input("Ingresa un número entero: "))
resultado = "Par" if numero % 2 == 0 else "Impar"
print(resultado)

#5:
edad = int(input("Ingresa tu edad: "))
resultado = "Puedes votar" if edad >= 18 else "No puedes votar"
print(resultado) 