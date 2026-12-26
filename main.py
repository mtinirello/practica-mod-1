#Práctica integradora Python y SQL
#Gestión de productos y ventas de tecnología

nombre_producto = "Notebook Lenovo"
precio = 850000.50
stock = 12
descuento = True

#Mostrar un resumen 

print (f"Nombre: {nombre_producto}")
print (f"Precio: {precio}")
print (f"Stock: {stock}")
print (f"Descuento: {descuento}")

tipo_dato_nombre = type (nombre_producto)
print (tipo_dato_nombre)

precios = [150000,850000,450000,120000,250000]

for precio in precios:
    if precio >= 500000:
        print ("Precio caro")
    else: 
        print ("Precio económico")

almacen = {
    "Notebook":10,
    "Mouse":25,
    "Teclado": 15
}

almacen ["Monitor"] = 8

stock_mouse = almacen["Mouse"]

print(almacen)
print(stock_mouse)

def resumen_estadistico (numeros):
    suma = sum(numeros)
    cantidad = len(numeros)

    promedio = suma / cantidad

    return suma, promedio, cantidad 

suma, promedio, cantidad = resumen_estadistico(precios)

print (suma)
print (promedio)

import sqlite3

conexion = sqlite3.connect("ventas.db")

cursor = conexion.cursor()

cursor.execute(""" 
CREATE TABLE IF IT NOT EXISTS ventas_tecnologia (
    id INTENGER PRIMARY KEY,
    producto TEXT NOT NULL,
    categoria TEXT,
    pais TEXT NOT NULL,
    precio_unitario REAL NOT NULL,
    cantidad INTEGER NOT NULL
 )
 """)
