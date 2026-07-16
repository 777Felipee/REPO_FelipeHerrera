






# Valida El texto 
def validar_texto(texto):
    return texto.strip() != ""

# Valida el peso del producto
def validar_peso(peso_texto):
    try:
        peso = float(peso_texto)
        return peso > 0
    except ValueError:
        print("Error: El peso debe ser un número válido.")
        return False

# Valida el precio del producto
def validar_precio(precio_texto):
    try:
        precio = int(precio_texto)
        return precio > 0
    except ValueError:
        print("Error: El precio debe ser un número entero válido.")
        return False

# Valida las unidades del producto
def validar_unidades(unidades_texto):
    try:
        unidades = int(unidades_texto)
        return unidades >= 0
    except ValueError:
        print("Error: Las unidades deben ser un número entero válido.")
        return False

# Buscar el codigo, si encuentra el codigo ingresado = True
def buscar_codigo(codigo, productos):
    codigo = codigo.lower()
    for clave in productos:
        if clave.lower() == codigo:
            return True
    return False

# Diferenciara si son compatibles los codigos/claves
def obtener_clave_real(codigo, productos):
    codigo = codigo.lower()
    for clave in productos:
        if clave.lower() == codigo:
            return clave
    return None

# Validar codigos para saber si el producto esta repetido
def validar_codigo_nuevo(codigo, productos):
    if not validar_texto(codigo):
        print("Error: El código no puede estar vacío.")
        return False
    return not buscar_codigo(codigo, productos)


#=====================================================================================================================================================================================
# opc
def leer_opc():
    while True:
        try:
            opcion = int(input("Ingrese una opcion : "))
            if opcion in range(1, 7):
                return opcion
            else:
                print("Debe seleccionar una opcion valida ")
        except ValueError:
            print("Debe seleccionar una opcion valida ")

# opc1 buscara en todos los def, para mostrar en pantalla
def unidades_por_categoria(categoria, productos, stock):
    total = 0
    for codigo in productos:
        categoria_producto = productos[codigo][1]
        if categoria_producto.lower() == categoria.lower():
            total += stock[codigo][1]
    print(f"El total de unidades disponibles es: {total}")

# Opc2 busqueda de productos por rango de precio
def busqueda_precio(precio_minimo, precio_maximo, producto, stock):
    encontrados = []
    for codigo in stock:
        precio = stock[codigo][0]
        unidades = stock[codigo][1]
        if precio_minimo <= precio <= precio_maximo and unidades != 0:
            nombre = producto[codigo][0]
            encontrados.append(f"{nombre}----{codigo}")

    encontrados.sort()
    if len(encontrados) == 0:
        print("No hay productos en ese rango de precios ")
    else:
        print(f"Los productos encontrados son : {encontrados}")

# Opc3 busca precios, si existen los actualiza
def actualizar_precios(codigo, nuevo_precio, stock):
    if buscar_codigo(codigo, stock):
        clave_real = obtener_clave_real(codigo, stock)
        stock[clave_real][0] = nuevo_precio
        return True
    return False

# Opc4 
def agregar_producto(codigo, nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro, precio, unidades, productos, stock):
    if buscar_codigo(codigo, productos):
        return False
    productos[codigo] = [nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro]
    stock[codigo] = [precio, unidades]
    return True

# opc5
def eliminar_producto(codigo, productos, stock):
    if buscar_codigo(codigo, productos):
        clave_real = obtener_clave_real(codigo, productos)
        del productos[clave_real]
        del stock[clave_real]
        return True
    return False

# Menu Principal
def mostrar_menu():
    print("=" * 14 + " MENÚ PRINCIPAL " + "=" * 14)
    print("1. Unidades por categoría")
    print("2. Búsqueda de productos por rango de precio")
    print("3. Actualizar precio de producto")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    print("=" * 44)

# diccionarios
def main():
    productos = {
        'M001': ['Alimento Premium', 'comida', 'DogPlus', 10, True, False],
        'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8, False, False],
        'M003': ['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
        'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
        'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
        'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2, False, False]
    }
    stock = {
        'M001': [32990, 12],
        'M002': [9990, 0],
        'M003': [5490, 25],
        'M004': [7990, 5],
        'M005': [11990, 7],
        'M006': [24990, 3],
    }

    while True:
        mostrar_menu()
        opcion = leer_opc()

        if opcion == 1:
            categoria = input("Ingrese categoria a consultar: ")
            unidades_por_categoria(categoria, productos, stock)

        elif opcion == 2:
            while True:
                try:
                    precio_minimo = int(input("Ingrese precio minimo: "))
                    precio_maximo = int(input("Ingrese precio maximo: "))
                    break
                except ValueError:
                    print("Debe ingresar valores enteros")
            busqueda_precio(precio_minimo, precio_maximo, productos, stock)
        
        elif opcion == 3:
            seguir = "s"
            while seguir == "s":
                codigo = input("Ingrese codigo del producto ")
                while True:
                    try:
                        nuevo_precio = int(input("Ingrese nuevo precio: "))
                        break
                    except ValueError:
                        print("Debe ingresar un valor entero")
                actualizado = actualizar_precios(codigo, nuevo_precio, stock)
                if actualizado:
                    print("Precio actualizado")
                else:
                    print("El codigo no existe")

                seguir = input("¿Desea actualizar otro precio (s/n)?: ").lower()
        
        elif opcion == 4:
            codigo = input("Ingrese codigo del producto: ")
            nombre = input("Ingrese nombre: ")
            categoria = input("Ingrese categoria: ")
            marca = input("Ingrese marca: ")
            peso_texto = input("Ingrese peso (Kg): ")
            importado_texto = input("¿Es importado? (s/n): ").lower()
            cachorro_texto = input("¿Es para cachorro? (s/n): ").lower()
            precio_texto = input("Ingrese precio: ")
            unidades_texto = input("Ingrese unidades: ")

            valido = True
            if not validar_codigo_nuevo(codigo, productos):
                print("El codigo no es valido o ya existe")
                valido = False
            if not validar_texto(nombre):
                print("El nombre no puede estar vacio")
                valido = False 
            if not validar_texto(categoria):
                print("La categoria no puede estar vacio")
                valido = False 
            if not validar_texto(marca):
                print("La marca no puede estar vacio")
                valido = False 
            if not validar_peso(peso_texto):
                print("El peso debe ser un numero mayor a 0")
                valido = False 
            if not validar_precio(precio_texto):
                print("El precio debe ser un numero mayor a 0")
                valido = False 
            if not validar_unidades(unidades_texto):
                print("Las unidades deben ser mayor o igual a 0")
                valido = False

            if valido:
                peso_kg = float(peso_texto)
                precio = int(precio_texto)
                unidades = int(unidades_texto)
                es_importado = importado_texto == "s"
                es_para_cachorro = cachorro_texto == "s"

                agregado = agregar_producto(codigo, nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro, precio, unidades, productos, stock)

                if agregado:
                    print("Producto agregado con éxito")
                else:
                    print("El codigo ya existe")
                
        elif opcion == 5:
            codigo = input("Ingresa el codigo del producto: ")
            eliminado = eliminar_producto(codigo, productos, stock)
            if eliminado:
                print("Producto eliminado")
            else:
                print("El codigo no existe")

        elif opcion == 6:
            print("Programa finalizado")
            break


if __name__ == "__main__":
    main()