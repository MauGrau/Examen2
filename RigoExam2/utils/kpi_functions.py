import pandas as pd

def calcular_kpis(df: pd.DataFrame) -> dict:
    """
    Calculo los KPIs que voy a mostrar en el dashboard principal.
    """

    total_proy = len(df)
    promedio_avance = df["PercentComplete"].mean()
    managers_criticos = df.loc[df["CriticalFlag"], "Manager"].nunique()
    presupuesto_medio = df["BudgetThousands"].mean()

    return {
        "total_proyectos": total_proy,
        "promedio_avance": promedio_avance,
        "managers_criticos": managers_criticos,
        "presupuesto_medio": presupuesto_medio,
    }
