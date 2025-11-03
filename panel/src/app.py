import streamlit as st
from utils.config import PAGE_CONFIG
from utils.data_loader import load_data
from pages import pagina1_vision, pagina2_salud, pagina3_distracciones, pagina4_conclusiones

# Configuración de página usando config.py
st.set_page_config(**PAGE_CONFIG)

# Ocultar elementos de Streamlit y ajustar padding superior
st.markdown("""
    <style>
        [data-testid="stSidebarNav"] {display: none;}
        .block-container {
            padding-top: 1rem;
        }
        .st-emotion-cache-1y4p8pa {
            padding-top: 1rem;
        }
    </style>
    <script>
        // Scroll to top cuando cambia la página
        window.parent.document.querySelector('section.main').scrollTo(0, 0);
    </script>
""", unsafe_allow_html=True)

# Cargar datos usando data_loader.py
df = load_data()

# Sidebar - sin margen superior adicional
st.sidebar.title("📚 Navegación")

opciones = {
    "📊 Visión General": pagina1_vision,
    "🏥 Salud Mental y Física": pagina2_salud,
    "📱 Distracciones": pagina3_distracciones,
    "🎯 Conclusiones": pagina4_conclusiones
}

opcion = st.sidebar.radio(
    "Selecciona una sección:",
    list(opciones.keys()),
    label_visibility="collapsed"
)

# Detectar cambio de página y hacer scroll al inicio
if 'current_page' not in st.session_state:
    st.session_state.current_page = opcion
elif st.session_state.current_page != opcion:
    st.session_state.current_page = opcion
    st.markdown(
        """
        <script>
            window.parent.document.querySelector('section.main').scrollTo(0, 0);
        </script>
        """,
        unsafe_allow_html=True
    )

st.sidebar.info(f"**Total estudiantes:** {len(df)}")

# Renderizar página seleccionada
opciones[opcion].render(df)