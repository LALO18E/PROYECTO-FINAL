import time
from itertools import combinations

# --- 1. CONFIGURACIÓN Y FUNCIONES BÁSICAS ---

def calcular_area(p1, p2, p3):
    return 0.5 * abs(p1[0]*(p2[1] - p3[1]) + 
                     p2[0]*(p3[1] - p1[1]) + 
                     p3[0]*(p1[1] - p2[1]))

def producto_cruz(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

# --- 2. ALGORITMO LENTO (FUERZA BRUTA) ---
def solucion_fuerza_bruta(puntos):
    n = len(puntos)
    max_area = 0
    # Tres bucles anidados: O(N^3)
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                a = calcular_area(puntos[i], puntos[j], puntos[k])
                if a > max_area:
                    max_area = a
    return max_area

# --- 3. ALGORITMO RÁPIDO (CONVEX HULL) ---
def obtener_cierre_convexo(puntos):
    puntos = sorted(set(puntos))
    if len(puntos) <= 1: return puntos
    
    lower = []
    for p in puntos:
        while len(lower) >= 2 and producto_cruz(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
        
    upper = []
    for p in reversed(puntos):
        while len(upper) >= 2 and producto_cruz(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
        
    return lower[:-1] + upper[:-1]

def solucion_optimizada(puntos):
    # Paso 1: Reducir puntos
    hull = obtener_cierre_convexo(puntos)
    
    # Paso 2: Buscar solo en el Hull
    if len(hull) < 3: return 0
    
    max_area = 0
    # Usamos combinaciones sobre un conjunto mucho más pequeño (H)
    for trio in combinations(hull, 3):
        a = calcular_area(*trio)
        if a > max_area:
            max_area = a
    return max_area

# --- 4. BLOQUE DE COMPARACIÓN (MAIN) ---
def main():
    print(f"{'='*50}")
    print("COMPARACIÓN DE RENDIMIENTO: FUERZA BRUTA vs OPTIMIZADO")
    print(f"{'='*50}\n")

    # Leer archivo
    puntos = []
    try:
        with open("campo.in", "r") as f:
            for line in f:
                parts = list(map(int, line.split()))
                if len(parts) == 2:
                    if parts[0] == -1 and parts[1] == -1: break
                    puntos.append((parts[0], parts[1]))
    except FileNotFoundError:
        print("Error: No se encuentra campo.in")
        return

    n = len(puntos)
    print(f"Datos cargados: {n} postes.")
    print("-" * 50)

    # --- MEDIR FUERZA BRUTA ---
    print(f"1. Ejecutando Fuerza Bruta (O(N^3))")
    start_time = time.perf_counter()
    
    area_bruta = solucion_fuerza_bruta(puntos)
    
    end_time = time.perf_counter()
    tiempo_bruto = end_time - start_time
    print(f"   -> Terminado. Área: {area_bruta}")
    print(f"   -> Tiempo: {tiempo_bruto:.6f} segundos")

    print("-" * 50)

    # --- MEDIR OPTIMIZADO ---
    print(f"2. Ejecutando Optimizado (Hull + O(H^3))")
    start_time = time.perf_counter()
    
    area_opt = solucion_optimizada(puntos)
    
    end_time = time.perf_counter()
    tiempo_opt = end_time - start_time
    print(f"   -> Terminado. Área: {area_opt}")
    print(f"   -> Tiempo: {tiempo_opt:.6f} segundos")

    print("-" * 50)

if __name__ == "__main__":
    main()
