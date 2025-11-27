import streamlit as st
import pandas as pd

def apply_sidebar_filters(df: pd.DataFrame) -> pd.DataFrame:
    """
    Pongo los filtros en el sidebar y regreso el DataFrame filtrado.
    Uso las columnas: State, Category, Manager, PercentComplete.
    """

    st.sidebar.subheader("Filtros")

    # saco los valores únicos de cada columna para los filtros
    estados = sorted(df["State"].unique())
    categorias = sorted(df["Category"].unique())
    managers = sorted(df["Manager"].unique())

    # aquí el usuario elige qué quiere ver
    estado_sel = st.sidebar.multiselect("Estado", estados, default=estados)
    categoria_sel = st.sidebar.multiselect("Categoría", categorias, default=categorias)
    avance_min = st.sidebar.slider("Avance mínimo (%)", 0, 100, 0)
    manager_sel = st.sidebar.multiselect("Manager", managers, default=managers)

    # aplico los filtros uno por uno
    df_filtrado = df[
        df["State"].isin(estado_sel)
        & df["Category"].isin(categoria_sel)
        & df["Manager"].isin(manager_sel)
        & (df["PercentComplete"] >= avance_min)
    ].copy()

    return df_filtrado
