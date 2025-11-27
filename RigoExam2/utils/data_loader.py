import pandas as pd

def load_exam_data() -> pd.DataFrame:
    """
    Leo el archivo exam_data.csv desde la carpeta data.
    Aquí es donde cambiaría si el archivo tuviera otro nombre.
    """
    df = pd.read_csv("data/exam_data.csv")
    return df
