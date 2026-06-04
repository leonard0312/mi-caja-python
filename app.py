import streamlit as st

# Configuración de la página web en el navegador
st.set_page_config(page_title="Caja New-Code", page_icon="🛍️", layout="centered")

st.title("🛍️ SISTEMA DE CAJA WEB NEW-CODE")
st.write("Versión en la Nube - Acceso desde cualquier dispositivo")
st.divider()

# 1. Entrada del cliente
nombre_cliente = st.text_input("Ingresa el nombre del cliente:", placeholder="Ej. Juan Pérez")

# Estado de la sesión para almacenar los productos
if "productos" not in st.session_state:
    st.session_state.productos = []

if nombre_cliente:
    st.subheader(f"📋 Registrando productos para: {nombre_cliente}")
    
    # Formulario para añadir artículos
    with st.form("nuevo_articulo", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            articulo = st.text_input("Nombre del artículo:", placeholder="Ej. Camisa")
        with col2:
            precio = st.number_input("Precio del artículo (USD):", min_value=0.0, step=1.0, value=0.0)
            
        boton_agregar = st.form_submit_button("➕ Agregar a la cuenta")
        
        if boton_agregar and articulo:
            st.session_state.productos.append({"nombre": articulo, "precio": precio})
            st.success(f"¡{articulo} agregado!")

    # Mostrar la factura si hay productos
    if st.session_state.productos:
        st.write("### --- RESUMEN DE FACTURA ---")
        
        total_sin_descuento = 0
        nombres_lista = []
        
        # Listar productos con opción de eliminar
        for i, p in enumerate(st.session_state.productos):
            col_p, col_btn = st.columns([4, 1])
            col_p.text(f"• {p['nombre']}: {p['precio']:.2f} USD")
            total_sin_descuento += p['precio']
            nombres_lista.append(p['nombre'])
            
            # Botón pequeño por si quieren borrar un producto mal digitado
            if col_btn.button("🗑️", key=f"del_{i}"):
                st.session_state.productos.pop(i)
                st.rerun()
            
        # Cálculos de tu lógica de negocio
        descuento = total_sin_descuento * 0.20
        total_con_descuento = total_sin_descuento - descuento
        articulos_comprados = ", ".join(nombres_lista)
        
        st.divider()
        st.write(f"**Artículos totales:** {articulos_comprados if articulos_comprados else 'Ninguno'}")
        st.write(f"**Total bruto:** {total_sin_descuento:.2f} USD")
        st.write(f"**Descuento aplicado (20%):** -{descuento:.2f} USD")
        st.info(f"### 💰 Total a pagar: {total_con_descuento:.2f} USD")
        
        # Botón para resetear todo
        if st.button("🔄 Nueva venta / Limpiar"):
            st.session_state.productos = []
            st.rerun()