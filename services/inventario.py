import json
import copy
'''
cargar_productos:
Abrir un archivo JSON.
Leer su contenido.
Convertirlo en una lista de diccionarios.
Devolver esa lista.
Si el archivo no existe, devolver una lista vacía.
Si el JSON está mal formado, mostrar un mensaje de error y devolver None.
'''
def cargar_productos(ruta_archivo):
    try:
        with open(ruta_archivo, "r", encoding="utf-8") as archivo_productos:
            resultado = json.load(archivo_productos)
            if type(resultado) is not list:
                print("Se ha producido un error: los datos deben ser una lista.")
                return []
            else:
                return resultado
    except FileNotFoundError:
        print("Se ha producido un error: el archivo de los datos no existe.")
        return []
    except json.JSONDecodeError:
        print("Se ha producido un error: el archivo JSON está mal formado.")
        return None
'''
Recibir la ruta del archivo.
Recibir la lista de productos.
Guardar los datos en formato JSON.
Utilizar una indentación de cuatro espacios.
Conservar los caracteres especiales.
Devolver True si se guarda correctamente.
Devolver False si ocurre un error de escritura.
'''
def guardar_productos(ruta_archivo, productos):
    try:
        with open(ruta_archivo, "w", encoding="utf-8") as archivo_productos:
            json.dump(productos, archivo_productos, indent=4, ensure_ascii=False)
        return True    
    except (OSError, TypeError) as err:
        print("Se ha producido un error al intentar guardar el archivo: ", err)
        return False

# Encontrar un producto por ID.
def buscar_producto(productos, id_producto):
    if productos is None:
        print("Se ha producido un error: la lista de productos no existe")
        return None
    for producto in productos:
        if producto["id"] == id_producto:
            return producto
    return None
# Calcular el valor total del inventario
def calcular_valor_inventario(productos):
    total = 0
    if productos is not None:
        for producto in productos:
            total += producto["precio"] * producto["stock"]
    return total
#Modificar existencias sin permitir valores negativos
def _actualizar_stock(productos, id_producto, cantidad):
    if type(cantidad) is not int:
        print("Error: La cantidad debe ser un número entero.")
        return False
    producto = buscar_producto(productos, id_producto)
    if producto is None:
        print("Error: Producto no encontrado.")
        return False
    if not producto.get("activo", False):
        print("Error: Producto está desactivado.")
        return False
    stock_modificado = producto["stock"] + cantidad
    if stock_modificado >= 0:
        producto["stock"] = stock_modificado
        return True
    else:
        print("Error: No se puede establecer un stock negativo.")
        return False
'''
Requisitos

1. Validar el nombre

Debe ser una cadena de texto.
No puede estar vacío.
No puede contener únicamente espacios.

2. Validar el precio

Debe ser un número (int o float).
Debe ser mayor que cero.
No se aceptan booleanos.

3. Validar el stock

Debe ser un entero.
No puede ser negativo.
No se aceptan booleanos.

4. Generar automáticamente un ID
⚠️ Pero cuidado: no puedes asumir que los identificadores siempre
 son consecutivos ni que la lista está ordenada. Si la lista está vacía,
   el primer ID debe ser 1. En el caso de que haya productos,
   el ID debe ser uno más que el ID máximo existente.
5. Guardar el producto

Si todos los datos son válidos:

Crear un diccionario.
Añadirlo a la lista.
Devolver el producto creado.

Si algún dato es incorrecto:

No modificar la lista.
Devolver None.
'''
def _agregar_producto(productos, nombre, precio, stock):
    if productos is None:
        print("Se ha producido un error: la lista de productos no existe")
        return None
    if type(nombre) is not str or nombre.strip() == "":
        print("Se ha producido un error: el nombre debe ser una cadena de texto.")
        print("No puede estar vacío.")
        print("No puede contener únicamente espacios.")
        return None
    if type(precio) not in [int, float] or precio <= 0:
        print("Se ha producido un error: el precio debe ser un número.")
        print("Debe ser mayor que cero.")
        return None
    if type(stock) is not int or stock < 0:
        print("Se ha producido un error: el stock debe ser un número entero.")
        print("No puede ser negativo.")
        return None
    
    if len(productos) > 0:
        max_id = 0
        for producto in productos:
            if int(producto["id"]) > max_id:
                max_id = int(producto["id"])
        id = max_id + 1
    else:
        id = 1
    producto = {
                "id": id,
                "nombre": nombre.strip(),
                "precio": precio,
                "stock": stock, 
                "activo": True
                }
    productos.append(producto)
    return producto

'''
Guardar los cambios al actualizar stock
'''
def registrar_entrada(productos, archivo, id_producto, cantidad):
    productos_backup = copy.deepcopy(productos)
    resultado = _actualizar_stock(productos, id_producto, cantidad)
    if resultado:
        if guardar_productos(archivo, productos):
            return True
        productos[:] = productos_backup
    return False
    
'''
Guardar los cambios al añadir producto
'''
def registrar_producto(productos, archivo, nombre, precio, stock):
    productos_backup = copy.deepcopy(productos)
    resultado = _agregar_producto(productos, nombre, precio, stock)
    if resultado is not None:
        if guardar_productos(archivo, productos):
            return resultado, True
        productos[:] = productos_backup
    return None, False