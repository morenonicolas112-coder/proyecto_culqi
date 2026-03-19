from transform import transform
import pandas as pd

def load():

    df = transform()

    output_file = "afiliaciones_limpias.xlsx"

    df.to_excel(output_file, index=False, engine="openpyxl")

    print("Carga completada")
    print("Archivo generado:", output_file)


if __name__ == "__main__":
    load()