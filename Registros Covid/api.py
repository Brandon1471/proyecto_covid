# api.py
import pandas as pd
from sodapy import Socrata

DATASET_ID = "gt2j-8ykr"
DOMINIO = "www.datos.gov.co"

def fetch_casos(limite, departamento):
    """
    Consulta los casos de COVID para un departamento dado.
    Retorna un DataFrame de pandas con los resultados filtrados.
    """
    client = Socrata(DOMINIO, None)

    filtro = f"departamento_nom='{departamento.upper()}'"
    results = client.get(DATASET_ID, limit=limite, where=filtro)
    df = pd.DataFrame.from_records(results)

    if df.empty:
        return pd.DataFrame()

    columnas = ["ciudad_municipio_nom", "departamento_nom", "edad", "fuente_tipo_contagio", "estado"]
    columnas_presentes = [c for c in columnas if c in df.columns]
    return df[columnas_presentes]
