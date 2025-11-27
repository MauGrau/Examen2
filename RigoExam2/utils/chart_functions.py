import pandas as pd
import plotly.express as px

def scatter_avance_presupuesto(df: pd.DataFrame):
    fig = px.scatter(
        df,
        x="BudgetThousands",
        y="PercentComplete",
        color="State",
        hover_data=["ProjectID", "ProjectName", "Manager", "Category", "Country"],
        labels={
            "BudgetThousands": "Presupuesto (K)",
            "PercentComplete": "Avance (%)",
            "State": "Estado"
        },
        title="Avance vs Presupuesto ($)"
    )
    return fig

def resumen_por_manager(df: pd.DataFrame) -> pd.DataFrame:
    resumen = (
        df.groupby("Manager")
        .agg(
            TotalProyectos=("ProjectID", "count"),
            AvancePromedio=("PercentComplete", "mean"),
            PresupuestoTotal=("BudgetThousands", "sum"),
        )
        .reset_index()
    )
    return resumen
