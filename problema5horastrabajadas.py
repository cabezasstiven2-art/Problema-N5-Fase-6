# =====================================================================
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Solución al Problema 5: Registro y Auditoría de Horas Semanales
# =====================================================================

def calcular_y_clasificar_jornada(fila_recurso):
    """
    Módulo (función) para calcular la suma total de horas semanales 
    por recurso y clasificar su jornada.
    """
    nombre = fila_recurso
    # Sumar las horas desde la columna Lunes hasta Viernes (índices 1 a 5) 
    total_horas = sum(fila_recurso[1:6]) 
    
    # Lógica de Negocio: Clasificación según umbral de 40 horas 
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"
        
    return nombre, total_horas, clasificacion

def ejecutar_sistema_horas():
    """
    Función principal para gestionar la matriz y mostrar la salida.
    """
    # Matriz: 4 recursos y horas trabajadas por día 
    # Formato: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_recursos = [
        ["Estudiante E", 8, 9, 8, 10, 7],     # Total: 42 (Sobretiempo)
        ["Ana López", 8, 8, 8, 8, 8],         # Total: 40 (Horario Estándar)
        ["Carlos Ruiz", 9, 10, 9, 8, 9],      # Total: 45 (Sobretiempo)
        ["Marta Soler", 7, 8, 7, 8, 7]        # Total: 37 (Horario Estándar)
    ]
    
    print("--- INFORME DE JORNADA LABORAL ---")
    
    # Procesamiento de cada recurso en la matriz
    for recurso in matriz_recursos:
        # Llamada al módulo de cálculo y clasificación
        nombre, total, jornada = calcular_y_clasificar_jornada(recurso)
        
        # Salida: Imprimir nombre, total de horas y clasificación 
        print(f"Nombre del Recurso: {nombre}")
        print(f"Total Horas Semanales: {total}")
        print(f"Clasificación: {jornada}")
        print("-" * 35)

# Ejecución del programa
if __name__ == "__main__":
    ejecutar_sistema_horas()