import json

def listar_productos(): #Esta funcion lista todos los productos disponibles
    with open("productos.json", "r") as productos: #abro archivo en modo lectura
        datos = json.load(productos) #guardo datos en una lista
        print("-------------------")
        print("Listado de productos: ")
        print("-------------------")
        for producto in datos: #recorro la lista e imprimo
            print(f"id: {producto['id']} | Nombre: {producto['nombre']}")
            print(f"Categoría: {producto['categoria']}")
            print(f"Precio: {producto['precio']}")
            print(f"Stock: {producto['stock']}")
            print("-------------------------------------")
    return 0

def agregar_producto(): #Esta funcion permite agregar nuevos productos al archivo
    with open("productos.json", "r") as productos: #leo el archivo
        diccionario = json.load(productos)

        #pido datos
        id = int(input("ingrese el id del producto "))
        nombre = input("ingrese el nombre del producto ")
        categoria = input("ingrese la categoria del producto ")
        precio = int(input("ingrese el precio del producto "))
        stock = int(input("ingrese el stock disponible del producto "))

        #armo nuevo diccionario con nuevo producto
        nuevo_producto = {
            "id":id,
            "nombre": nombre,
            "categoria": categoria,
            "precio": precio,
            "stock": stock
        }
        #guardo el diccionario nuevo producto en la lista de diccionarios original del archivo
        diccionario.append(nuevo_producto)

    with open("productos.json", "w") as productos: #Reescribo el archivo con toda la data vieja+nueva
        json.dump(diccionario, productos, indent=4)
    return 0
        
def buscar_producto_por_nombre(): #Esta funcion permite realizar la busqueda e impresion de un producto en particular por su nombre
    nombre_a_buscar = input("ingrese el nombre del producto a buscar ")
    with open("productos.json", "r") as archivo:
        productos = json.load(archivo)
    for producto in productos:
        if producto["nombre"] == nombre_a_buscar:
            print(producto)
    return 0

def modificar_stock(): #Esta funcion permite modificar el stock de un producto existente
    nombre_producto = input("ingrese el nombre del producto que desea modificar: ")
    stock = int(input("ingrese el nuevo stock: "))
    with open("productos.json", "r") as archivo:
        productos = json.load(archivo)
    for producto in productos:
        if producto["nombre"]== nombre_producto:
            producto["stock"] = stock
    with open("productos.json", "w") as archivo:
        json.dump(productos, archivo, indent=4)
    return 0

def eliminar_producto(): #Esta funcion permite eliminar un producto por nombre
    nombre_producto = input("ingrese el nombre del producto que desea eliminar ")
    with open("productos.json", "r") as archivo:
        productos = json.load(archivo)
    for producto in productos:
        if producto["nombre"] == nombre_producto:
            productos.remove(producto)
            break
    with open("productos.json", "w") as archivo:
        json.dump(productos, archivo, indent=4)
    return 0

def muestreo_por_categoria(): #Esta funcion permite mostrar los productos por categoria
    categorias = set()
    with open("productos.json", "r") as archivo:
        productos = json.load(archivo)
    for producto in productos:
        categorias.add(producto["categoria"])
    for categoria in categorias:
        print("-------------------------------")
        print(f"Categoria: {categoria.upper()}")
        for producto in productos:
            if producto["categoria"] == categoria:
                print(producto)
    return 0

def generar_estadisticas(): #Esta funcion Genera estadisticas, al no saber que estadistica generar, estoy manejando maximos y minimos de stock, acumuladores y llamo nuevamente al muestreo por categoria
    cantidad_total_productos = 0
    stock_total = 0
    flag_producto_mas_stock_primera_vez = True
    producto_mas_stock = 0
    producto_menos_stock = 0

    with open("productos.json", "r") as archivo:
        productos = json.load(archivo)
    for i in range (len(productos)):
        cantidad_total_productos += 1
        stock_total += productos[i]["stock"]
        if flag_producto_mas_stock_primera_vez == True:
            producto_mas_stock = productos[i]
            producto_menos_stock = productos[i]
            flag_producto_mas_stock_primera_vez = False
        elif productos[i]["stock"] > producto_mas_stock["stock"]:
            producto_mas_stock = productos[i]
        elif productos[i]["stock"] < producto_menos_stock["stock"]:
            producto_menos_stock = productos[i]
    print("-------------------------")
    print("Reporte de Estadisticas: ")        
    print("-------------------------")
    print(f"cantidad de productos: {cantidad_total_productos}")
    print(f"Total de stock: {stock_total}")
    print(f"Prodcuto con mas stock: {producto_mas_stock}")
    print(f"Producto con menos stock: {producto_menos_stock}")
    print("Productos por categoria: ")
    muestreo_por_categoria()
    return 0

def generar_reporte_csv(): #Esta funcion genera un Reporte CSV con los datos del Json
    with open("productos.json", "r") as archivo:
        productos = json.load(archivo)
    with open("reporte_CSV.csv", "w") as reporte_csv:
        reporte_csv.write("id,nombre,categoria,precio,stock\n")
        for producto in productos:
            reporte_csv.write(f"{producto['id']},{producto['nombre']},{producto['categoria']},{producto['precio']},{producto['stock']}\n")
    return 0