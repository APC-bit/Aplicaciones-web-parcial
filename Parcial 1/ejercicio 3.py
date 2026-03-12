def analizar_texto(*args, **kwargs):
    
    total_vocales = 0
    total_palabras = 0
    
    for texto in args:
        
        if kwargs.get("contar_vocales"):
            for letra in texto.lower():
                if letra in "aeiou":
                    total_vocales += 1
        
        if kwargs.get("contar_palabras"):
            palabras = texto.split()
            total_palabras += len(palabras)
    
    if kwargs.get("contar_vocales"):
        print("Total de vocales:", total_vocales)
    
    if kwargs.get("contar_palabras"):
        print("Total de palabras:", total_palabras)


analizar_texto("Hola mundo", "Python es genial", contar_vocales=True)