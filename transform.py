import pandas as pd
from extract import extract

def transform():

    df = extract()

    # quitar espacios en columnas de texto
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.strip()

    # normalizar texto
    df["nombre_comercial"] = df["nombre_comercial"].str.upper()
    df["razon_social"] = df["razon_social"].str.upper()
    df["vendedor"] = df["vendedor"].str.upper()

    # correos en minúscula
    df["correo"] = df["correo"].str.lower()

    # limpiar telefono (solo numeros)
    df["telefono"] = df["telefono"].astype(str).str.replace(r"\D", "", regex=True)

    # validar ruc (11 digitos)
    df = df[df["ruc"].astype(str).str.len() == 11]

    # eliminar duplicados
    df = df.drop_duplicates(subset="ruc")

    print("Transformación completada")
    print("Registros después de limpieza:", len(df))

    return df
