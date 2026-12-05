# Nombre del estudiante: kevin david sierra martinez 
# Grupo: 213022A_224
# Programa: Ingeneria electronica
# Codigo fuente: autoria propia  
# Descripcion: solucion del problema  (horas semanales y clasificacion de jornadas)

matriz_horas = [
    ["Ana",8, 8, 8, 8, 8],
    ["Carlos", 9, 8, 9, 8, 8],
    ["Lucia", 8, 7.5, 8, 8, 6.5],
    ["Mateo", 10, 9, 8, 9, 7],]

def clasificar_jornada(matriz: list[list]) -> list[tuple]:
    reporte = []
    for fila in matriz:
        nombre = fila[0]
        total_horas = sum(fila[1:])

        if total_horas > 40:
            estado = "sobretiempo"
        else:
            estado = "horario estandar"

        reporte.append((nombre, total_horas, estado))
    return reporte
resultados = clasificar_jornada(matriz_horas)

print("\n--- REPORTE SEMANAL DE JORNADAS ---")
for nombre, total_horas, estado in resultados:
    print(f"Recurso: {nombre} | total horas: {total_horas} | jornada: {estado}")
