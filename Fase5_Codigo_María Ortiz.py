print("------------------------------------------------------------")
print("# Universidad Nacional Abierta y a Distancia - UNAD")
print("# Curso: Fundamentos de Programación")
print("# Fase 5 - Evaluación Final POA")
print("# Problema 1: Clasificación de compromiso de sesiones")
print("# Estudiante:María Alejandra Ortiz Ruiz")
print("------------------------------------------------------------")

# Matriz con datos de sesiones: [ID Cliente, Duración (segundos), Eventos Clics]
sesiones = [
    [101, 200, 10],
    [102, 45, 2],
    [103, 120, 5],
    [104, 300, 12],
    [105, 80, 4]
]

# Función para clasificar el nivel de compromiso

def clasificar_sesion(duracion, clics):
    """
    Determina el nivel de compromiso de una sesión según su duración y clics.
    Retorna 'Alto', 'Medio' o 'Bajo' según las condiciones establecidas.
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

# Generar informe de clasificación

print("Informe de compromiso de clientes de una sesión.\n")
print("ID Cliente\tDuración\tClics\tNivel de Compromiso")
print("------------------------------------------------------------")

for sesion in sesiones:
    id_cliente, duracion, clics = sesion
    nivel = clasificar_sesion(duracion, clics)
    print(f"{id_cliente}\t\t{duracion}\t\t{clics}\t\t{nivel}")

# Fin del programa

