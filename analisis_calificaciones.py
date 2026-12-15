from functools import reduce


ESTUDIANTES = (
    {"nombre": "Ana", "calificaciones": (8.5, 9.0, 7.5)},
    {"nombre": "Luis", "calificaciones": (6.0, 5.5, 7.0)},
    {"nombre": "Maria", "calificaciones": (9.5, 9.0, 10.0)},
    {"nombre": "Carlos", "calificaciones": (7.0, 7.5, 6.5)},
    {"nombre": "Sofia", "calificaciones": (5.0, 6.0, 6.5)},
)


calcular_promedio = lambda calificaciones: round(
    reduce(lambda acumulado, nota: acumulado + nota, calificaciones) / len(calificaciones),
    2,
)

agregar_promedio = lambda estudiante: {
    **estudiante,
    "promedio": calcular_promedio(estudiante["calificaciones"]),
}

obtener_estado = lambda estudiante: {
    **estudiante,
    "estado": "Aprobado" if estudiante["promedio"] >= 7 else "Reprobado",
}

es_aprobado = lambda estudiante: estudiante["promedio"] >= 7

aplicar = lambda funcion, datos: tuple(map(funcion, datos))

filtrar = lambda funcion, datos: tuple(filter(funcion, datos))


def mostrar_reporte(estudiantes_con_estado):
    nombres = tuple(map(lambda e: e["nombre"], estudiantes_con_estado))
    promedios = tuple(map(lambda e: e["promedio"], estudiantes_con_estado))
    estados = tuple(map(lambda e: e["estado"], estudiantes_con_estado))
    reporte = tuple(zip(nombres, promedios, estados))
    imprimir_linea = lambda registro: print(
        f"Estudiante: {registro[0]} | Promedio: {registro[1]} | Estado: {registro[2]}"
    )
    tuple(map(imprimir_linea, reporte))
    return reporte


def main():
    procesar_promedio = agregar_promedio
    procesar_estado = obtener_estado

    estudiantes_con_promedio = aplicar(procesar_promedio, ESTUDIANTES)
    estudiantes_con_estado = aplicar(procesar_estado, estudiantes_con_promedio)

    print("=== REPORTE ACADEMICO - FACULTAD DE CIENCIAS INFORMATICAS ===")
    reporte = mostrar_reporte(estudiantes_con_estado)

    aprobados = filtrar(es_aprobado, estudiantes_con_estado)
    nombres_aprobados = tuple(map(lambda e: e["nombre"], aprobados))

    promedio_general = round(
        reduce(
            lambda acumulado, estudiante: acumulado + estudiante["promedio"],
            estudiantes_con_estado,
            0,
        )
        / len(estudiantes_con_estado),
        2,
    )

    mejor_estudiante = reduce(
        lambda actual, candidato: actual if actual["promedio"] >= candidato["promedio"] else candidato,
        estudiantes_con_estado,
    )

    print("\n=== RESUMEN ===")
    print(f"Aprobados: {nombres_aprobados}")
    print(f"Total aprobados: {len(aprobados)}")
    print(f"Promedio general del grupo: {promedio_general}")
    print(f"Mejor estudiante: {mejor_estudiante['nombre']} ({mejor_estudiante['promedio']})")

    print("\n=== VERIFICACION ===")
    print(f"Datos originales intactos: {ESTUDIANTES[0]}")
    print(f"Datos procesados (nueva estructura): {estudiantes_con_estado[0]}")

    return reporte


if __name__ == "__main__":
    main()
