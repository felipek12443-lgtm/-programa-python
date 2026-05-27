#nombre:oscar felipe devia
#fundamentos de programacion
#grupo: 634
matriz_horas = [#  L  M MI  J  V
    ["Juan Pérez", 8, 8, 9, 8, 8],
    ["Ana Gómez", 8, 7, 8, 8, 8],
    ["Carlos Ruiz", 9, 10, 9, 9, 8],
    ["María López", 8, 8, 8, 8, 8]
]

def calcular_jornada(recurso):
    """
    Función que recibe la lista de un recurso, calcula sus horas totales
    y determina su clasificación.
    """
    # Sumamos las horas desde la posición 1 hasta la 5 (Lunes a Viernes)
    total_horas = sum(recurso[1:])

    # Lógica de negocio para clasificar la jornada
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return total_horas, clasificacion


def main():
    print("==================================================")
    print("      INFORME DE JORNADAS LABORALES - UNAD        ")
    print("==================================================")
    print(f"{'Nombre del Recurso':<18} | {'Total Horas':<11} | {'Clasificación':<16}")
    print("--------------------------------------------------")

    for recurso in matriz_horas:
        nombre = recurso[0]
        horas_totales, tipo_jornada = calcular_jornada(recurso)
        print(f"{nombre:<18} | {horas_totales:<11} | {tipo_jornada:<16}")

    print("==================================================")


if __name__ == "__main__":
    main()