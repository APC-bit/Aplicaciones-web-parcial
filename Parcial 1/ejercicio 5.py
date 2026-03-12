estudiantes = []

while True:
    nombre = input("Nombre (fin para terminar): ")
    if nombre.lower() == "fin":
        break
    nota = float(input("Nota: "))
    estudiantes.append({"nombre": nombre, "nota": nota})

def promedio_notas(est):
    return sum(e["nota"] for e in est) / len(est)

def mejor_estudiante(est):
    return max(est, key=lambda e: e["nota"])

def peor_estudiante(est):
    return min(est, key=lambda e: e["nota"])

print("\n--- REPORTE ---")
print("Estudiantes:", len(estudiantes))
print("Promedio:", promedio_notas(estudiantes))

mejor = mejor_estudiante(estudiantes)
peor = peor_estudiante(estudiantes)

print("Mejor:", mejor["nombre"], "-", mejor["nota"])
print("Peor:", peor["nombre"], "-", peor["nota"])