from itertools import combinations

def area_triangulo(p1, p2, p3):
    x1, y1 = p1
    x2, y2 = p2
    x3, y3 = p3
    return abs(x1*(y2 - y3) + x2*(y3 - y1) + x3*(y1 - y2)) // 2

def main():
    puntos = []
    
    # Lee archivo
    with open("campo.in", "r") as f:
        for linea in f:
            linea = linea.strip()
            if not linea:
                continue
            x, y = map(int, linea.split())
            if x == -1 and y == -1:
                break
            puntos.append((x, y))
    
    if len(puntos) < 3:
        print("No hay suficientes puntos para formar un triángulo.")
        return
    
    mejor_area = -1
    mejor_trio = None
    
    # Fuerza bruta
    for trio in combinations(puntos, 3):
        area = area_triangulo(*trio)
        if area > mejor_area:
            mejor_area = area
            mejor_trio = trio
    
    # Escribir resultado
    with open("campo.out-FB", "w") as f:
        for x, y in mejor_trio:
            f.write(f"{x} {y}\n")
    
    print(f"Triángulo de área máxima encontrado: {mejor_area}")
    print("Puntos guardados en campo.out-FB:")
    for p in mejor_trio:
        print(p)

if __name__ == "__main__":
    main()