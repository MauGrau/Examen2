import streamlit as st
import utils.home_page as home_page
import utils.analysis_page as analysis_page

# Configuración básica del dashboard
st.set_page_config(
    page_title="Dashboard multi-página",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Selector de página en el sidebar
with st.sidebar:
    pagina = st.radio(
        "Navegación",
        ["Dashboard principal de proyectos", "Análisis de Proyectos"]
    )

# Llamo a la página que toca
if pagina == "Dashboard principal de proyectos":
    home_page.main()
else:
    analysis_page.main()
