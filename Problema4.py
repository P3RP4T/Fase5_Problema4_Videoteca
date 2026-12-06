# Nombre del estudiante: Bryan Andrés Pérez Patiño
# Grupo: 615
# Programa: Ingeniería Multimedia
# Código fuente: Autoría propia & Perplexity AI

# Fase 5 - Problema 4: Videoteca digital
# Cuenta los títulos que cumplen al mismo tiempo dos criterios:
# calificación mayor o igual al umbral y año mayor o igual al año límite.

# Valores definidos para el problema
UMBRAL_CALIFICACION = 8
ANIO_LIMITE = 2015
# Matriz del catálogo: [Título, Año de lanzamiento, Calificación (1 a 10 según rotten tomatoes), Género]
CATALOGO = [
    ["Parasite", 2019, 9.9, "Drama"],
    ["El Padrino", 1972, 9.7, "Crimen"],
    ["Dune: Parte Dos", 2024, 9.2, "Ciencia ficción"],
    ["Oppenheimer", 2023, 9.3, "Drama"],
    ["El caballero de la noche", 2008, 9.4, "Acción"],
    ["Titanic", 1997, 8.8, "Romance"],
    ["Avatar: El camino del agua", 2022, 7.6, "Ciencia ficción"],
    ["Joker", 2019, 6.8, "Crimen"],
]


def contar_titulos(matriz, umbral, anio_limite):
    """Devuelve cuántos títulos cumplen ambos criterios."""
    contador = 0
    for titulo in matriz:
        anio = titulo[1]
        calificacion = titulo[2]
        if calificacion >= umbral and anio >= anio_limite:
            contador = contador + 1
    return contador


# Programa principal
print("VIDEOTECA DIGITAL")
print("-----------------")
for titulo in CATALOGO:
    print(titulo[0], "-", titulo[1], "-", titulo[2], "-", titulo[3])

print()
print("Umbral de calificación:", UMBRAL_CALIFICACION)
print("Año límite:", ANIO_LIMITE)

total = contar_titulos(CATALOGO, UMBRAL_CALIFICACION, ANIO_LIMITE)

print("Títulos que cumplen ambos criterios:", total)

# Mostrar los títulos solo si el usuario lo pide
respuesta = input("¿Quieres saber cuáles son esos títulos? (sí/no): ")
respuesta = respuesta.strip().lower()

if respuesta == "sí" or respuesta == "si":
    print("Títulos que cumplen ambos criterios:")
    for titulo in CATALOGO:
        if titulo[2] >= UMBRAL_CALIFICACION and titulo[1] >= ANIO_LIMITE:
            print("-", titulo[0])
else:
    print("Programa finalizado.")
