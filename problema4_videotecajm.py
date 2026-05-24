# =====================================================
# PROBLEMA 4 - VIDEOTECA DIGITAL
# Curso: Fundamentos de Programación (213022) - UNAD
# =====================================================

def contar_titulos_populares(titulos, umbral_calificacion, anio_limite):
    """Función que cuenta títulos populares y recientes"""
    conteo = 0
    for titulo in titulos:
        anio = titulo[1]
        calificacion = titulo[2]
        
        if calificacion >= umbral_calificacion and anio >= anio_limite:
            conteo += 1
    return conteo


# ==================== DATOS INICIALES ====================
videoteca = [
    ["Dune: Parte Dos", 2024, 8.5, "Ciencia Ficción"],
    ["Oppenheimer", 2023, 8.9, "Drama"],
    ["The Batman", 2022, 7.8, "Acción"],
    ["Everything Everywhere All at Once", 2022, 7.8, "Ciencia Ficción"],
    ["Spider-Man: No Way Home", 2021, 8.2, "Acción"],
    ["Joker", 2019, 8.4, "Drama"],
    ["The Godfather", 1972, 9.2, "Drama"],
    ["Barbie", 2023, 6.8, "Comedia"],
    ["The Shawshank Redemption", 1994, 9.3, "Drama"],
    ["Interstellar", 2014, 8.7, "Ciencia Ficción"]
]

# ==================== PROGRAMA PRINCIPAL ====================
print("=== VIDEOTECA DIGITAL - ANÁLISIS DE TÍTULOS ===\n")

umbral = 8.0
anio_minimo = 2020

resultado = contar_titulos_populares(videoteca, umbral, anio_minimo)

print(f"Umbral de calificación: {umbral} o superior")
print(f"Año límite: {anio_minimo} o más reciente")
print(f"\n✅ Cantidad de títulos populares y recientes: {resultado}\n")

print("Títulos que cumplen los criterios:")
for titulo in videoteca:
    if titulo[2] >= umbral and titulo[1] >= anio_minimo:
        print(f"• {titulo[0]} ({titulo[1]}) - Calificación: {titulo[2]}")

print("\n" + "="*55)
print("Fin del programa - Problema 4 resuelto correctamente")
print("="*55)