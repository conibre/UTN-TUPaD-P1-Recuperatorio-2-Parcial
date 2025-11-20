import csv
import os

# --- 1. CONFIGURACIÓN ---
# La estructura principal es una lista de diccionarios: 
# [{"TITULO": "...", "CANTIDAD": 0}, ...]
NOMBRE_ARCHIVO = "catalogo.csv"
FIELDNAMES = ["TITULO", "CANTIDAD"]

# --- 2. GESTIÓN DE CSV (Persistencia) ---

def inicializar_csv_y_cargar_catalogo():
    """
    Crea el archivo CSV con encabezados si no existe y carga el catálogo.
    NOTA: Al no usar try/except, la conversión a int() fallará si el CSV contiene datos corruptos.
    """
    catalogo = []
    
    # Si el archivo no existe, lo crea con encabezado y retorna vacío
    if not os.path.exists(NOMBRE_ARCHIVO):
        with open(NOMBRE_ARCHIVO, "w", newline="", encoding="utf-8") as archivo:
            escritor = csv.DictWriter(archivo, fieldnames=FIELDNAMES)
            escritor.writeheader()
        return catalogo
    
    # Lectura del archivo existente
    with open(NOMBRE_ARCHIVO, newline="", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            # Conversion de CANTIDAD a entero.
            cantidad = int(fila["CANTIDAD"]) 
            if cantidad < 0:
                cantidad = 0
            
            catalogo.append({"TITULO": fila["TITULO"], "CANTIDAD": cantidad})
                    
    return catalogo


def guardar_catalogo(catalogo):
    """
    Sobrescribe el archivo CSV con el catálogo actual.
    """
    with open(NOMBRE_ARCHIVO, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=FIELDNAMES)
        escritor.writeheader()
        escritor.writerows(catalogo)
    print("Catálogo guardado correctamente en el CSV.")


# --- 3. FUNCIONES DE BÚSQUEDA Y VALIDACIÓN ---

def normalizar_titulo(titulo):
    """Normaliza el título (limpia espacios y minúsculas) para búsquedas robustas."""
    return titulo.strip().lower()


def buscar_libro(catalogo, titulo_buscado):
    """
    Busca un libro por título normalizado.
    
    Returns:
        dict | None: El diccionario del libro si se encuentra, None en caso contrario.
    """
    titulo_normalizado = normalizar_titulo(titulo_buscado)
    for libro in catalogo:
        if normalizar_titulo(libro["TITULO"]) == titulo_normalizado:
            return libro
    return None

def es_titulo_duplicado(catalogo, titulo_nuevo):
    """Verifica la unicidad del título."""
    return buscar_libro(catalogo, titulo_nuevo) is not None

def validar_cantidad_positiva(texto_cantidad):
    """Valida que el texto sea un entero positivo o cero, sin usar excepciones."""
    if not texto_cantidad:
        return None
        
    texto_cantidad = texto_cantidad.strip()
    
    # Verifica si es un número entero positivo o cero
    if not texto_cantidad.isdigit(): 
        return None
    
    # Si pasa la validación isdigit, es seguro convertirlo
    cantidad = int(texto_cantidad)
    
    if cantidad >= 0:
        return cantidad
    else:
        return None

# --- 4. FUNCIONALIDADES DEL MENÚ ---

def mostrar_catalogo(catalogo):
    """Opción 3: Lista todos los libros con su stock actual."""
    print("\n--- CATALOGO COMPLETO ---")
    if not catalogo:
        print("El catálogo está vacío.")
        return

    for libro in catalogo:
        print(f"Título: {libro['TITULO']} | Stock: {libro['CANTIDAD']} ejemplares.")
    print("-----------------------------\n")

def consultar_disponibilidad(catalogo):
    """Opción 4: Busca un título y muestra el stock."""
    print("\n--- CONSULTAR DISPONIBILIDAD ---")
    titulo = input("Ingrese el título del libro a consultar: ").strip()

    if not titulo:
        print("El título no puede estar vacío.")
        return

    libro = buscar_libro(catalogo, titulo)
    if libro:
        print(f"Libro encontrado: '{libro['TITULO']}'. Stock actual: {libro['CANTIDAD']} ejemplares.")
    else:
        print("Título no encontrado en el catálogo.")

def listar_agotados(catalogo):
    """Opción 5: Muestra solo los títulos con CANTIDAD == 0."""
    print("\n--- LIBROS AGOTADOS ---")
    agotados = []
    for libro in catalogo:
        if libro["CANTIDAD"] == 0:
            agotados.append(libro)

    if not agotados:
        print("No hay libros agotados en el catálogo.")
        return
    
    for libro in agotados:
        print(f"Título: {libro['TITULO']}")
    print("--------------------------\n")

def obtener_titulo_valido(catalogo):
   
    titulo_valido = False
    titulo = ""
    
    while not titulo_valido:
        titulo = input("Ingrese el título: ").strip()
        
        if not titulo:
            print("El título no puede estar vacío.")
        elif es_titulo_duplicado(catalogo, titulo):
            print("Título duplicado. Intente con otro.")
        else:
            titulo_valido = True # Condición de salida
            
    return titulo

def obtener_cantidad_valida(mensaje):
    cantidad_valida = False
    cantidad = None

    while not cantidad_valida:
        cant_str = input(mensaje).strip()
        cantidad = validar_cantidad_positiva(cant_str)

        if cantidad is not None:
            cantidad_valida = True # Condición de salida
        else:
            print("Cantidad inválida. Debe ser un entero no negativo.")
            
    return cantidad

def agregar_titulo_individual(catalogo):
    """Opción 6: Alta de un libro individual."""
    print("\n--- AGREGAR NUEVO TÍTULO ---")
    
    titulo = obtener_titulo_valido(catalogo)
    
    cantidad = obtener_cantidad_valida("Ingrese la cantidad inicial (entero >= 0): ")

    nuevo_libro = {"TITULO": titulo, "CANTIDAD": cantidad}
    catalogo.append(nuevo_libro)
    guardar_catalogo(catalogo) # Persistir el cambio

def ingresar_titulos_multiples(catalogo):
    """Opción 1: Permite cargar varios libros de una vez."""
    print("\n--- CARGA MÚLTIPLE DE TÍTULOS ---")
    
    num_libros = None
    num_valido = False
    while not num_valido:
        num_libros_str = input("¿Cuántos libros desea cargar? ").strip()
        num_libros = validar_cantidad_positiva(num_libros_str)
        if num_libros is not None and num_libros > 0:
            num_valido = True
        else:
            print("Ingrese un número entero positivo para la cantidad de libros.")
    
    libros_cargados = 0
    i = 0
    while i < num_libros:
        print(f"\n--- Libro {i + 1} de {num_libros} ---")
        
        # Validar título
        titulo = obtener_titulo_valido(catalogo)

        # Validar cantidad
        cantidad = obtener_cantidad_valida("Ingrese la cantidad inicial (entero >= 0): ")

        nuevo_libro = {"TITULO": titulo, "CANTIDAD": cantidad}
        catalogo.append(nuevo_libro)
        libros_cargados += 1
        print(f"Título '{titulo}' agregado temporalmente.")
        i += 1
        
    if libros_cargados > 0:
        guardar_catalogo(catalogo) # Persistir todos los cambios

def ingresar_ejemplares(catalogo):
    """Opción 2: Sumar una cantidad a un título existente."""
    print("\n--- INGRESAR EJEMPLARES (AUMENTO DE STOCK) ---")
    titulo = input("Ingrese el título del libro: ").strip()
    libro = buscar_libro(catalogo, titulo)

    if not libro:
        print("Título no encontrado.")
        return
    
    sumar_cantidad = None
    sumar_valida = False
    while not sumar_valida:
        sumar_str = input(f"Ingrese la cantidad de ejemplares a SUMAR a '{libro['TITULO']}' (actual: {libro['CANTIDAD']}): ").strip()
        sumar_cantidad = validar_cantidad_positiva(sumar_str)
        if sumar_cantidad is not None and sumar_cantidad > 0:
            sumar_valida = True
        else:
            print("Cantidad inválida. Debe ser un entero positivo.")
    
    libro["CANTIDAD"] += sumar_cantidad
    guardar_catalogo(catalogo) # Persistir el cambio

def actualizar_ejemplares(catalogo, tipo_operacion):
    """
    Opción 7 y 8: Maneja préstamo (resta 1) y devolución (suma 1).
    tipo_operacion: 'P' para Préstamo, 'D' para Devolución.
    """
    if tipo_operacion == 'P':
        print("\n--- PRÉSTAMO (-1) ---")
    else:
        print("\n--- DEVOLUCIÓN (+1) ---")

    titulo = input("Ingrese el título del libro: ").strip()
    libro = buscar_libro(catalogo, titulo)

    if not libro:
        print("Título no encontrado.")
        return
    
    if tipo_operacion == 'P':
        # Préstamo: restar 1 solo si CANTIDAD > 0
        if libro["CANTIDAD"] > 0:
            libro["CANTIDAD"] -= 1
            guardar_catalogo(catalogo)
            print(f"Préstamo de '{libro['TITULO']}' registrado. Stock restante: {libro['CANTIDAD']}")
        else:
            print(f"No se puede prestar '{libro['TITULO']}'. Stock agotado (0 ejemplares).")
    
    elif tipo_operacion == 'D':
        # Devolución: sumar 1
        libro["CANTIDAD"] += 1
        guardar_catalogo(catalogo)
        print(f"Devolución de '{libro['TITULO']}' registrada. Stock actual: {libro['CANTIDAD']}")

# --- 5. MENÚ INTERACTIVO (Punto de entrada) ---

def mostrar_menu():
    """Menú interactivo principal en bucle."""
    catalogo = inicializar_csv_y_cargar_catalogo() # Cargar el catálogo al inicio
    print(f"Catálogo cargado inicialmente con {len(catalogo)} títulos.")
    
    # Bucle while para el menú
    ejecutando = True
    while ejecutando: 
        print("\n" + "="*40)
        print("BIBLIOTECA ESCOLAR - Menu Principal")
        print("="*40)
        print("1. Ingresar títulos (múltiples)")
        print("2. Ingresar ejemplares (sumar stock a existente)")
        print("3. Mostrar catálogo")
        print("4. Consultar disponibilidad")
        print("5. Listar agotados")
        print("6. Agregar título (individual)")
        print("7. Préstamo (-1)")
        print("8. Devolución (+1)")
        print("9. Salir")
        print("="*40)
        
        opcion = input("Ingrese su opción: ").strip()
        
        match opcion:
            case "1":
                ingresar_titulos_multiples(catalogo)
            case "2":
                ingresar_ejemplares(catalogo)
            case "3":
                mostrar_catalogo(catalogo)
            case "4":
                consultar_disponibilidad(catalogo)
            case "5":
                listar_agotados(catalogo)
            case "6":
                agregar_titulo_individual(catalogo)
            case "7":
                actualizar_ejemplares(catalogo, 'P')
            case "8":
                actualizar_ejemplares(catalogo, 'D')
            case "9":
                print("\nGracias por utilizar la aplicación de la Biblioteca. Hasta pronto.")
                ejecutando = False # Condición de salida del bucle while principal
            case _:
                print("\nLa opción seleccionada no es válida. Intente de nuevo.")

# --- INICIO DEL PROGRAMA ---
if __name__ == "__main__":
    mostrar_menu()