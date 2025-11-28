import sys  # --- CLASE DE UTILIDAD PARA COLORES ---

class Color:
    VERDE = '\033[92m'
    ROJO = '\033[91m'
    AZUL = '\033[94m'
    RESET = '\033[0m'

# --- FUNCIÓN DE VISUALIZACIÓN ---
def imprimir_tablero(n, m, camino):
    """ Imprime una representación visual del tablero. O = Origen, D = Destino, * = Pasos del robot """
    tablero = [[' . ' for _ in range(m)] for _ in range(n)]
    
    # Marcar el camino (si existe)
    if camino:
        for r, c in camino:
            tablero[r][c] = f' {Color.VERDE}*{Color.RESET} '
    
    # Marcar Origen y Destino
    tablero[0][0] = f' {Color.AZUL}O{Color.RESET} '
    tablero[n-1][m-1] = f' {Color.AZUL}D{Color.RESET} '

    print(f"\n{Color.AZUL}--- Representación Gráfica ---{Color.RESET}")
    print(f"O = Origen, D = Destino, * = Pasos del Robot")
    
    print("   " + "----" * m)
    for fila in tablero:
        print(" |" + "|".join(fila) + " |")
    print("   " + "----" * m)
    print()

# --- BUSCAR SI EXISTE AL MENOS UN CAMINO ---
def resolver_camino_unico(n, m, fila=0, col=0, camino=None):
    if camino is None:
        camino = []
    
    # Fuera de límites
    if fila >= n or col >= m:
        return False

    camino.append((fila, col))

    # ¿Llegamos al destino?
    if fila == n - 1 and col == m - 1:
        return True

    # Mover Derecha (+3 columnas)
    if col + 3 < m and resolver_camino_unico(n, m, fila, col + 3, camino):
        return True
    
    # Mover Abajo (+2 filas)
    if fila + 2 < n and resolver_camino_unico(n, m, fila + 2, col, camino):
        return True

    # Backtracking
    camino.pop()
    return False

# --- BUSCAR TODOS LOS CAMINOS POSIBLES ---
def encontrar_todos_los_caminos(n, m, fila=0, col=0, camino_actual=None, todas_soluciones=None):
    if camino_actual is None:
        camino_actual = []
    if todas_soluciones is None:
        todas_soluciones = []

    # Fuera de límites
    if fila >= n or col >= m:
        return

    camino_actual.append((fila, col))

    # Llegamos al destino → guardar copia del camino
    if fila == n - 1 and col == m - 1:
        todas_soluciones.append(list(camino_actual))
    else:
        # Intentar Derecha (+3)
        if col + 3 < m:
            encontrar_todos_los_caminos(n, m, fila, col + 3, camino_actual, todas_soluciones)
        
        # Intentar Abajo (+2)
        if fila + 2 < n:
            encontrar_todos_los_caminos(n, m, fila + 2, col, camino_actual, todas_soluciones)

    # Backtracking (siempre se hace, incluso al llegar al destino)
    camino_actual.pop()

def main(): 
    while True:
        print("=====")
        print(f"{Color.AZUL}Nuevo{Color.RESET}")
        print("=====")
        
        try:
            entrada = input("Ingrese número de FILAS (n) o 'salir' para terminar: ").strip()
            if entrada.lower() == 'salir':
                print(f"{Color.VERDE}¡Hasta la próxima!{Color.RESET}")
                break
                
            n = int(entrada)
            m = int(input("Ingrese número de COLUMNAS (m): "))
            
            if n <= 0 or m <= 0:
                print(f"{Color.ROJO}Error: Las dimensiones deben ser positivas.{Color.RESET}")
                continue
                
        except ValueError:
            print(f"{Color.ROJO}Error: Por favor ingrese números enteros válidos.{Color.RESET}")
            continue

        # --- A: Existe al menos un camino? ---
        print(f"\n{Color.AZUL}Buscando si existe al menos un camino...{Color.RESET}")
        ruta = []
        existe = resolver_camino_unico(n, m, camino=ruta)
        
        if existe:
            print(f"{Color.VERDE}Camino encontrado!{Color.RESET}")
            print(f"Pasos: {ruta}")
            imprimir_tablero(n, m, ruta)
        else:
            print(f"{Color.ROJO}No es posible llegar al destino con movimientos +3 derecha y +2 abajo.{Color.RESET}")
            imprimir_tablero(n, m, [])
            print("Prueba con otras dimensiones.\n")
            continue  # Vuelve a pedir nuevas dimensiones

        # --- B: Todos los caminos posibles ---
        print(f"{Color.AZUL}Buscando TODOS los caminos posibles...{Color.RESET}")
        todas_las_rutas = []
        encontrar_todos_los_caminos(n, m, todas_soluciones=todas_las_rutas)
        
        print(f"\nSe encontraron {Color.VERDE}{len(todas_las_rutas)}{Color.RESET} camino(s) diferente(s):\n")
        for i, camino in enumerate(todas_las_rutas, 1):
            print(f"  Opción #{i}: {camino}")
        print()

if __name__ == "__main__":
    main()