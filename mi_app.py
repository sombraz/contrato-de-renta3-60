import streamlit as st
import google.generativeai as genai  # Importación correcta de la librería

# Configuración segura de la clave API desde Streamlit Secrets
try:
    genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])
except KeyError:
    st.error("❌ Error: Clave API de Google no encontrada. Verifica que esté configurada en Streamlit Secrets.")
    st.stop()

# Elementos básicos de la app para evitar pantalla vacía
st.set_page_config(page_title="Contrato de Renta", page_icon="📝")
st.title("📝 Generador/Asistente de Contrato de Renta")
st.subheader("Herramienta para ayudar con tus documentos de renta")

# Entrada del usuario
usuario_pregunta = st.text_area(
    "Escribe tu consulta o lo que necesites del contrato:",
    placeholder="Ej: ¿Qué cláusulas debe tener un contrato de renta en Ecuador? o Genera un borrador para un departamento en Quito..."
)

# Procesamiento y respuesta
if usuario_pregunta:
    with st.spinner("⏳ Procesando tu solicitud... Un momento por favor"):
        try:
            # Configuración del modelo Gemini
            modelo_gemini = genai.GenerativeModel("gemini-pro")
            respuesta_modelo = modelo_gemini.generate_content(usuario_pregunta)
            
            # Mostrar resultado
            st.success("✅ Respuesta lista:")
            st.write(respuesta_modelo.text)
        except Exception as e:
            st.error(f"⚠️ Ocurrió un error al obtener la respuesta: {str(e)}")
        finally:
            st.info("💡 Recuerda verificar la información con un profesional del derecho para adaptarla a tu caso específico.")

# Pie de página
st.markdown("---")
st.caption("Aplicación desarrollada para uso informativo | Ecuador - Provincia de Pichincha")
