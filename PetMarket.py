# ==============================================================================
# Nombre: Claudio Cortinez
# Asignatura: Fundamentos de Programacion
# Examen: Final Transversal (Forma F - Pet Market)
# ==============================================================================

productos = {
    "PER01": ["Proplan Perro Adulto 15kg", "comida", "Purina", 65000],
    "GAT01": ["Whiskas Gato Carne 3kg", "comida", "Whiskas", 12000],
    "PER02": ["Arnes de Paseo Ajustable", "accesorio", "ZeDog", 18500],
    "GAT02": ["Rascador Tres Niveles", "accesorio", "CatIt", 32000],
    "SNA01": ["Snack Dental Fresh", "snack", "DentaStix", 4500]
}

stock = {
    "PER01": 10,
    "GAT01": 15,
    "PER02": 5,
    "GAT02": 3,
    "SNA01": 25
}

def validar_codigo_nuevo(codigo, productos):
    if not codigo or codigo.isspace():
        return False
    if codigo.upper() in [c.upper() for c in productos.keys()]:
        return False
    return True

def validar_nombre(nombre):
    if not nombre or nombre.isspace():
        return False
    return True

def validar_categoria(categoria):
    if not categoria or categoria.isspace():
        return False
    return True

def validar_marca(marca):
    if not marca or marca.isspace():
        return False
    return True


def unidades_categoria(categoria_buscar, productos, stock):
    total_unidades = 0
    for cod, info in productos.items():
        if info[1].lower() == categoria_buscar.lower():
            total_unidades += stock.get(cod, 0)
    print(f"\nEl total de unidades disponibles en '{categoria_buscar}' es: {total_unidades}")

def busqueda_por_rango_precio(productos, stock):
    print("\n--- BÚSQUEDA POR RANGO DE PRECIO ---")
    try:
        precio_min = int(input("Ingrese precio mínimo: "))
        precio_max = int(input("Ingrese precio máximo: "))
        
        if precio_min > precio_max:
            print("Error: El precio mínimo no puede ser mayor al precio máximo.")
            return

        encontrados = False
        print("\nProductos en el rango solicitado:")
        for cod, info in productos.items():
            precio = info[3]
            if precio_min <= precio <= precio_max:
                print(f"[{cod}] {info[0]} - Marca: {info[2]} - Precio: ${precio} - Stock: {stock.get(cod, 0)}")
                encontrados = True
        
        if not encontrados:
            print("No se encontraron productos en este rango de precios.")
    except ValueError:
        print("Error: Debe ingresar valores numéricos enteros para los precios.")

def actualizar_precio(productos):
    print("\n--- ACTUALIZAR PRECIO DE PRODUCTO ---")
    codigo = input("Ingrese el código del producto a actualizar: ").strip().upper()
    
    if codigo in productos:
        try:
            nuevo_precio = int(input(f"Precio actual de {productos[codigo][0]} es ${productos[codigo][3]}. Ingrese nuevo precio: "))
            if nuevo_precio <= 0:
                print("Error: El precio debe ser mayor a cero.")
                return
            productos[codigo][3] = nuevo_precio
            print("¡Precio actualizado con éxito!")
        except ValueError:
            print("Error: El precio debe ser un número entero válido.")
    else:
        print("Error: El código ingresado no existe en el sistema.")

def agregar_producto(productos, stock):
    print("\n--- AGREGAR NUEVO PRODUCTO ---")
    codigo = input("Ingrese nuevo código único (ej: PER03): ").strip().upper()
    if not validar_codigo_nuevo(codigo, productos):
        print("Error: Código inválido o ya se encuentra registrado.")
        return

    nombre = input("Ingrese nombre del producto: ").strip()
    if not validar_nombre(nombre):
        print("Error: El nombre no puede estar vacío.")
        return

    categoria = input("Ingrese categoría (ej: comida, accesorio, snack): ").strip().lower()
    if not validar_categoria(categoria):
        print("Error: La categoría no puede estar vacía.")
        return

    marca = input("Ingrese marca: ").strip()
    if not validar_marca(marca):
        print("Error: La marca no puede estar vacía.")
        return

    try:
        precio = int(input("Ingrese precio: "))
        cantidad = int(input("Ingrese stock inicial: "))
        if precio <= 0 or cantidad < 0:
            print("Error: El precio debe ser positivo y el stock no puede ser negativo.")
            return
        
        productos[codigo] = [nombre, categoria, marca, precio]
        stock[codigo] = cantidad
        print(f"¡Producto '{nombre}' registrado exitosamente!")
    except ValueError:
        print("Error: Precio y Stock deben ser números enteros válidos.")

def eliminar_producto(productos, stock):
    print("\n--- ELIMINAR PRODUCTO ---")
    codigo = input("Ingrese el código del producto a eliminar: ").strip().upper()
    
    if codigo in productos:
        nombre_eliminado = productos[codigo][0]
        del productos[codigo]
        if codigo in stock:
            del stock[codigo]
        print(f"¡Producto '{nombre_eliminado}' eliminado correctamente del sistema!")
    else:
        print("Error: El código ingresado no existe.")


def leer_opcion():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de productos por rango de precio")
    print("3. Actualizar precio de producto")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    print("====================================")
    try:
        return int(input("Ingrese opción: "))
    except ValueError:
        return 0  

ejecutando = True
while ejecutando:
    opcion = leer_opcion()
    
    if opcion == 1:
        categorias_existentes = set(info[1].lower() for info in productos.values())
        print(f"\nCategorías disponibles: {', '.join(categorias_existentes)}")
        
        while True:
            categoria_buscar = input("Ingrese categoría a consultar: ").strip().lower()
            if categoria_buscar in categorias_existentes:
                break
            print("Error: La categoría ingresada no existe en el catálogo. Intente nuevamente.")
            
        unidades_categoria(categoria_buscar, productos, stock)
        
    elif opcion == 2:
        busqueda_por_rango_precio(productos, stock)
        
    elif opcion == 3:
        actualizar_precio(productos)
        
    elif opcion == 4:
        agregar_producto(productos, stock)
        
    elif opcion == 5:
        eliminar_producto(productos, stock)
        
    elif opcion == 6:
        print("\n¡Gracias por utilizar Pet Market Software! Saliendo del sistema...")
        ejecutando = False
    else:
        print("Error: Opción inválida. Ingrese un número del 1 al 6.")