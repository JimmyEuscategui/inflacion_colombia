import pandas as pd

def cargar_y_limpiar(ruta):
    
    # Saltar la segunda fila (dd/mm/aaaa y %)
    df = pd.read_excel(ruta, skiprows=[1,2])

    # Reemplazar guiones por NaN
    df = df.replace("-", pd.NA)

    # Convertir fecha
    df["Fecha"] = pd.to_datetime(df["Fecha"], dayfirst=True, errors="coerce")

    # Arreglar columna mensual
    df["Inflación total(Dato fin de mes)"] = (
        df["Inflación total(Dato fin de mes)"]
        .astype(str)
        .str.replace(",", ".", regex=False)
    )

    df["Inflación total(Dato fin de mes)"] = pd.to_numeric(
        df["Inflación total(Dato fin de mes)"],
        errors="coerce"
    )

    # Arreglar columna anual
    df["Inflación total, anual(Dato fin de año)"] = (
        df["Inflación total, anual(Dato fin de año)"]
        .astype(str)
        .str.replace(",", ".", regex=False)
    )

    df["Inflación total, anual(Dato fin de año)"] = pd.to_numeric(
        df["Inflación total, anual(Dato fin de año)"],
        errors="coerce"
    )

    # Ordenar por fecha
    df = df.sort_values("Fecha")

    return df