import openpyxl
import pandas as pd

def extract():

    file_path = r"C:\ProgramData\Jenkins\.jenkins\jobs\Pipeline_Afiliaciones_Diarias\afiliaciones_nuevas_riesgos.csv"

    df = pd.read_csv(file_path)

    print("Extracción completada")
    print(f"Filas cargadas: {len(df)}")

    return df
