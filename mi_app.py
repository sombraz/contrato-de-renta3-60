import streamlit as st
from google import genai

# Configurar clave API de forma segura (desde Streamlit Secrets)
try:
    genai.configure(api_key=st.secrets["AIzaSyD1qhuK2u-SJHXkR54-eJ1d0cmLII35dQ0"])
except KeyError:
    st.error("Error: Clave API de Google no encontrada. Configúrala en Streamlit Secrets.")
    st.stop()  # Detener la app si no hay clave

# Título y elementos básicos (para evitar pantalla vacía)
st.title("✨ Mi Asistente con Gemini")
st.subheader("Escribe tu pregunta y obtén una respuesta")

# Entrada del usuario
pregunta = st.text_input("Tu pregunta aquí:")

# Procesar la solicitud con indicador de carga
if pregunta:
    with st.spinner("⏳ Generando respuesta... Por favor espera"):
        try:
            # Configurar el modelo y obtener respuesta
            modelo = genai.GenerativeModel("gemini-pro")
            respuesta = modelo.generate_content(pregunta)
            
            # Mostrar la respuesta
            st.success("Respuesta lista:")
            st.write(respuesta.text)
        except Exception as e:
            st.error(f"Ocurrió un error al obtener la respuesta: {str(e)}")
