print("--- SISTEMA DE CAJA INTERACTIVO NEW-CODE ---")

# 1. Pedimos el nombre del cliente
nombre_cliente = input("Ingresa el nombre del cliente: ")

# Crearemos una lista vacía para ir guardando los artículos que digites
lista_articulos = []
total_sin_descuento = 0

print(f"\nRegistrando productos para {nombre_cliente}. (Escribe 'fin' en el nombre del artículo para terminar)")
print("-" * 50)

# 2. Bucle infinito para registrar múltiples artículos
while True:
    articulo = input("Nombre del artículo: ")
    
    # Si el usuario escribe 'fin', rompemos el bucle y dejamos de pedir productos
    if articulo.lower() == 'fin':
        break
        
    precio = float(input(f"Precio de '{articulo}': "))
    
    # Guardamos el artículo en nuestra lista y sumamos su precio al total
    lista_articulos.append(articulo)
    total_sin_descuento = total_sin_descuento + precio

# 3. Calculamos el descuento del 20% al TOTAL de la compra
descuento = total_sin_descuento * 0.20
total_con_descuento = total_sin_descuento - descuento

# 4. Formateamos la lista de artículos para que se vea bonita separada por comas
articulos_comprados = ", ".join(lista_articulos)

# 5. El mensaje final estructurado tal como lo pediste
print("\n" + "="*40)
print("--- RESUMEN DE FACTURA ---")
print(f"Cliente: {nombre_cliente}")
print(f"Artículos: {articulos_comprados}")
print(f"Total sin descuento: {total_sin_descuento} USD")
print(f"Descuento aplicado (20%): {descuento} USD")
print(f"Total a pagar: {total_con_descuento} USD")
print("="*40)