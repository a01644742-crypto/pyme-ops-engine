import streamlit as st

st.set_page_config(page_title="MVP Queue", layout="centered")

st.title("🔥 Detector de Cuellos de Botella (MVP)")

# 1. INPUTS (Lo que yo voy a medir en la calle)
st.write("### 1. Datos del Negocio")
llegada = st.slider("¿Cuántos clientes llegan por hora?", 0, 100, 20)
capacidad_staff = st.slider("¿Cuántos atiende 1 empleado por hora?", 1, 30, 5)
empleados = st.slider("¿Cuántos empleados hay?", 1, 10, 2)

# 2. MATH (Sin complicaciones)
capacidad_total = capacidad_staff * empleados
if capacidad_total == 0: capacidad_total = 1 # Evitar división por cero
saturacion = llegada / capacidad_total

# 3. OUTPUT (Lo único que importa)
st.divider()
st.write("### 2. Diagnóstico")

col1, col2 = st.columns(2)
col1.metric("Capacidad Real", f"{capacidad_total} clientes/hr")

if saturacion > 1.0:
    col2.metric("Estado", "COLAPSO", delta="- DINERO", delta_color="inverse")
    st.error(f"⚠️ El sistema está al {saturacion:.0%}%. Los clientes se están yendo.")
else:
    col2.metric("Estado", "OPERATIVO", delta="OK", delta_color="normal")
    st.success(f"✅ Sistema estable al {saturacion:.0%}%.")