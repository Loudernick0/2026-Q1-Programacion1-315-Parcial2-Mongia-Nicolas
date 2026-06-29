from modulos import funciones

"""Programación I - Segundo Parcial - Alumno: Nicolas Mongia
Sistema de Gestión de Supermercado

Desarrollar un programa en Python que administre el inventario
 de productos de un supermercado
utilizando un archivo JSON como almacenamiento permanente.
El sistema deberá implementar un menú interactivo y permitir
 realizar operaciones CRUD,
consultas, estadísticas y exportación a CSV.

Menú requerido
1. Listar productos
2. Agregar producto
3. Buscar producto por nombre
4. Modificar stock
5. Eliminar producto
6. Mostrar productos por categoría
7. Mostrar estadísticas
8. Exportar reporte CSV
9. Guardar y salir

"""


def main():
    opcion = 0

    while opcion != 9:

        print("=================================================")
        print("Supermercado UTN - Python Market Version 2.0")
        print("=================================================")
        print("1. Listar productos")
        print("2. Agregar producto")
        print("3. Buscar producto por nombre")
        print("4. Modificar stock")
        print("5. Eliminar producto")
        print("6. Mostrar productos por categoría")
        print("7. Mostrar estadísticas")
        print("8. Exportar reporte CSV")
        print("9. Guardar y salir")

        opcion = int(input("Ingrese una opcion: "))

        match opcion:

            case 1:
                funciones.listar_productos()
            case 2:
                funciones.agregar_producto()
            case 3:
                funciones.buscar_producto_por_nombre()
            case 4:
                funciones.modificar_stock()
            case 5:
                funciones.eliminar_producto()
            case 6:
                funciones.muestreo_por_categoria()
            case 7:
                funciones.generar_estadisticas()
            case 8:
                funciones.generar_reporte_csv()
            case 9:
                print("Muchas gracias por usar Python Market!, Buenas Noches!!")
            case _:
                print("Error, Opcion Inválida, intente nuevamente")





    return 0




main()


