from itertools import combinations

def producto_cruz(o, a, b):
    """Giro: positivo = izquierda"""
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

def casco_convexo(puntos):
    """Monotone Chain - O(n log n)"""
    puntos = sorted(set(puntos))        # Elimina duplicados + ordena
    if len(puntos) <= 1:
        return puntos

    # Lower hull
    lower = []
    for p in puntos:
        while len(lower) >= 2 and producto_cruz(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)

    # Upper hull
    upper = []
    for p in reversed(puntos):
        while len(upper) >= 2 and producto_cruz(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)

    return lower[:-1] + upper[:-1]

def area(p1, p2, p3):
    """Área exacta (entera) usando fórmula del determinante"""
    return abs(p1[0]*(p2[1] - p3[1]) + p2[0]*(p3[1] - p1[1]) + p3[0]*(p1[1] - p2[1])) // 2

def main():
    print("TRIÁNGULO DE ÁREA MÁXIMA (Convex Hull + itertools)")
    print("=" * 60)

    # Leer puntos
    puntos = []
    try:
        with open("campo.in", "r") as f:
            for linea in f:
                linea = linea.strip()
                if not linea:
                    continue
                x, y = map(int, linea.split())
                if x == -1 and y == -1:
                    break
                puntos.append((x, y))
    except FileNotFoundError:
        print("Error: campo.in no encontrado")
        return

    print(f"→ Puntos leídos: {len(puntos)}")

    # reducir al casco convexo
    hull = casco_convexo(puntos)
    print(f"→ Puntos en el casco convexo: {len(hull)}")

    if len(hull) < 3:
        print("No hay triángulo con área positiva (puntos colineales).")
        return

    mejor_trio = max(
        combinations(hull, 3),
        key=lambda trio: area(*trio)
    )

    area_max = area(*mejor_trio)

    # Resultado
    print(f"\nTRIÁNGULO GANADOR (área = {area_max})")
    for p in mejor_trio:
        print(f"  {p[0]:4d} {p[1]:4d}")

    # Guardar salida
    with open("campo.out-mejora", "w") as f:
        for p in mejor_trio:
            f.write(f"{p[0]} {p[1]}\n")
 
if __name__ == "__main__":
    main()