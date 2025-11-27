import streamlit as st
from utils.data_loader import load_exam_data
import pandas as pd
import altair as alt

def main():
    # cargo datos
    df = load_exam_data()

    # columnas que voy a usar
    manager_col = "Manager"
    category_col = "Category"
    state_col = "State"
    progress_col = "PercentComplete"
    budget_col = "BudgetThousands"

    # título centrado
    st.markdown(
        "<h1 style='text-align: center;'>Visualizaciones y comparación</h1>",
        unsafe_allow_html=True
    )
    st.markdown("")

    # filtros en el sidebar (manager, categoría, estado)
    with st.sidebar:
        st.subheader("Filtros")

        managers = sorted(df[manager_col].unique())
        categorias = sorted(df[category_col].unique())
        estados = sorted(df[state_col].unique())

        managers_sel = st.multiselect("Selecciona Manager", managers, default=managers)
        categorias_sel = st.multiselect("Filtra por categoría", categorias, default=categorias)
        estado_sel = st.selectbox("Estado", ["Todos"] + estados)

    # copio el df para filtrar
    df_filtrado = df.copy()

    # filtro por manager
    df_filtrado = df_filtrado[df_filtrado[manager_col].isin(managers_sel)]

    # filtro por categoría
    df_filtrado = df_filtrado[df_filtrado[category_col].isin(categorias_sel)]

    # filtro por estado (si no es "Todos")
    if estado_sel != "Todos":
        df_filtrado = df_filtrado[df_filtrado[state_col] == estado_sel]

    # gráfico de dispersión Avance vs Presupuesto
    st.subheader("Avance vs Presupuesto (k$)")

    df_plot = df_filtrado.copy()
    df_plot[budget_col] = pd.to_numeric(df_plot[budget_col], errors="coerce")
    df_plot[progress_col] = pd.to_numeric(df_plot[progress_col], errors="coerce")
    df_plot = df_plot.dropna(subset=[budget_col, progress_col])

    if not df_plot.empty:
        chart = (
            alt.Chart(df_plot)
            .mark_circle(size=60)
            .encode(
                x=alt.X(budget_col, title="Budget (Thousands)"),
                y=alt.Y(progress_col, title="Percent Complete"),
                color=alt.Color(state_col, title="State"),
                tooltip=list(df_plot.columns)
            )
            .interactive()
        )
        st.altair_chart(chart, use_container_width=True)
    else:
        st.info("No hay datos suficientes para mostrar el gráfico.")

    # tabla con los datos filtrados
    st.subheader("Tabla filtrada")
    st.dataframe(df_filtrado, use_container_width=True)
