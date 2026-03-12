try:
    
    num1 = int(input("Ingrese el primer número: "))
    num2 = int(input("Ingrese el segundo número: "))
    
   
    resultado = num1 / num2
    
    print("Resultado de la división:", resultado)

except ValueError:
    print("Error: Debe ingresar números enteros")


except ZeroDivisionError:
    print("Error: No se puede dividir entre cero")