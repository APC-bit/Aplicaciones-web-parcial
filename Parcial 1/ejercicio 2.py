
def calcular_descuento(precio, descuento=10):
  
    descuento_aplicado = precio * (descuento / 100)
    
    precio_final = precio - descuento_aplicado
    
    return precio_final


total = 0

for i in range(3):
    precio = float(input("Ingrese el precio del producto: "))
   
    precio_final = calcular_descuento(precio)
    
    total += precio_final


print("Total a pagar con descuento:", total)