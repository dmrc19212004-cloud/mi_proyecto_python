# calculadora.py

# Funcion para sumar (sencilla)
def sumar(a, b):
    return a + b

# Funcion con ALTA COMPLEJIDAD CICLOMATICA
def procesar_pedido(estado_cliente, tipo_producto, cantidad):
    precio_base = 100

    # Primer nivel de decision
    if estado_cliente == "VIP":
        precio = precio_base * 0.90  
        
        # Segundo nivel de decision (anidado)
        if tipo_producto == "Premium":
            precio *= 0.85
            
            # Tercer nivel de decision (más anidado)
            if cantidad > 10:
                precio -= 5
        elif tipo_producto == "Estandar":
            precio *= 0.95
        else:
            precio = precio_base
            
    # Segundo bloque de decision
    elif estado_cliente == "Regular":
        if tipo_producto == "Premium" and cantidad > 5:
            precio = precio_base * 0.90
        else:
            precio = precio_base
            
    # Bloque final
    else:
        precio = precio_base
        
    return precio

# Llamadas
precio_final = procesar_pedido("VIP", "Premium", 12)
print(f"Precio del pedido: {precio_final}")
