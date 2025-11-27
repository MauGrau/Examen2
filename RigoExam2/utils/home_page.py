import streamlit as st
from utils.data_loader import load_exam_data
from utils.sidebar_filters import apply_sidebar_filters
from utils.kpi_functions import calcular_kpis

def main():
    # cargo los datos del csv
    df = load_exam_data()

    # aplico los filtros del sidebar
    df_filtrado = apply_sidebar_filters(df)

    # título centrado como en el ejemplo del profe
    st.markdown(
        "<h1 style='text-align: center;'>Dashboard principal de proyectos</h1>",
        unsafe_allow_html=True
    )
    st.markdown("")

    # calculo los KPIs con el DataFrame ya filtrado
    kpis = calcular_kpis(df_filtrado)

    # muestro los KPIs en 4 columnas
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Proyectos", kpis["total_proyectos"])

    with col2:
        st.metric("Promedio avance (%)", f"{kpis['promedio_avance']:.1f}")

    with col3:
        st.metric("Managers críticos", kpis["managers_criticos"])

    with col4:
        st.metric("Presupuesto medio (K)", f"{kpis['presupuesto_medio']:.1f}K")

    st.markdown("")

    # tabla de proyectos, limitada a 20 filas
    st.subheader("Listado de proyectos (máximo 20)")
    st.dataframe(df_filtrado.head(20), use_container_width=True)
