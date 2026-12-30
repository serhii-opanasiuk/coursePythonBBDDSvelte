from services.inventario import (
    
    buscar_producto,
    calcular_valor_inventario,
    cargar_productos,
    guardar_productos,
    registrar_entrada,
    registrar_producto
)
ruta_productos = "data/productos.json"


def main():
    productos = cargar_productos(ruta_productos)
    if productos is None:
        print("Se ha producido un error: no pude cargar los datos.")
        return
    print("=== INVENTORY MANAGER ===")

    # Prueba 1
    producto = buscar_producto(productos, 1)
    print("Producto encontrado:", producto)

    # Prueba 2
    valor = calcular_valor_inventario(productos)
    print("Valor del inventario:", valor)

    # Prueba 3
    resultado = registrar_entrada(productos, ruta_productos, 1, -3)
    if resultado:
        print("Stock actualizado:", "id del producto: 1,", "cantidad: -3")
    # Prueba 4
    producto, exito = registrar_producto(productos, ruta_productos, "Bobina 3-4", 6.01, 5)
    if exito:
        print("Producto ", producto, " ha sido añadido al stock con exito.")



if __name__ == "__main__":
    main()