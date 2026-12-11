"""Punto de entrada del gestor de tienda (menu interactivo en consola)."""

import almacen
import gestor
import reportes

ARCHIVO = "datos_ejemplo.json"


def pedir_numero(mensaje):
    # pide un numero al usuario hasta que escriba algo valido
    while True:
        temp2 = input(mensaje)
        try:
            return float(temp2)
        except ValueError:
            print("Eso no es un numero, intenta de nuevo.")


def cargar_datos_iniciales():
    print("Bienvenido al gestor de la tienda La Esquina")
    if almacen.hay_archivo(ARCHIVO):
        almacen.cargar_datos(ARCHIVO)
        print("Datos cargados de", ARCHIVO)


def mostrar_opciones():
    print("")
    print("1) Agregar producto")
    print("2) Registrar venta")
    print("3) Cotizar")
    print("4) Reporte de inventario")
    print("5) Resumen de ventas")
    print("6) Mas vendidos")
    print("7) Alertas de stock bajo")
    print("8) Guardar y salir")


def opcion_agregar_producto():
    c = input("Codigo: ")
    n = input("Nombre: ")
    p = pedir_numero("Precio: ")
    s = int(pedir_numero("Stock inicial: "))
    if gestor.agregarProducto(c, n, p, s):
        print("Producto agregado.")
    else:
        print("Error:", gestor.ultimo_error)


def opcion_registrar_venta():
    c = input("Codigo del producto: ")
    cant = int(pedir_numero("Cantidad: "))
    cli = input("Codigo de cliente (enter si no tiene): ")
    v = gestor.registrar_venta(c, cant, cli)
    if v is not None:
        print(v["ticket"])
    else:
        print("Error:", gestor.ultimo_error)


def opcion_cotizar():
    c = input("Codigo del producto: ")
    cant = int(pedir_numero("Cantidad: "))
    t = gestor.cotizar(c, cant)
    if t is not None:
        print("Total estimado (con IVA): $" + str(t))
    else:
        print("Error:", gestor.ultimo_error)


def opcion_reporte_inventario():
    reportes.reporte_inventario()


def opcion_resumen_ventas():
    reportes.resumen_ventas()


def opcion_mas_vendidos():
    for par in reportes.mas_vendidos():
        print(par[0], "->", par[1], "unidades")


def opcion_stock_bajo():
    bajos = reportes.productos_stock_bajo()
    if len(bajos) == 0:
        print("No hay productos con stock bajo.")
    else:
        for p in bajos:
            print("OJO:", p["nombre"], "solo tiene", p["stock"], "unidades")


def opcion_guardar_y_salir():
    almacen.guardar_datos(ARCHIVO)
    print("Datos guardados. Hasta luego.")


OPCIONES = {
    "1": opcion_agregar_producto,
    "2": opcion_registrar_venta,
    "3": opcion_cotizar,
    "4": opcion_reporte_inventario,
    "5": opcion_resumen_ventas,
    "6": opcion_mas_vendidos,
    "7": opcion_stock_bajo,
}


def menu():
    cargar_datos_iniciales()
    while True:
        mostrar_opciones()
        op = input("Opcion: ")
        if op == "8":
            opcion_guardar_y_salir()
            break
        accion = OPCIONES.get(op)
        if accion is None:
            print("Opcion no valida.")
        else:
            accion()


if __name__ == "__main__":
    menu()
