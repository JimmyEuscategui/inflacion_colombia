import pandas as pd

def analizar_inflacion(df):

    print("\n==============================")
    print("ANÁLISIS DE INFLACIÓN ANUAL")
    print("==============================\n")

    # Filtrar solo datos donde exista inflación anual
    df_anual = df[df["Inflación total, anual(Dato fin de año)"].notna()].copy()

    # Crear columna Año
    df_anual["Año"] = df_anual["Fecha"].dt.year

    # Agrupar por año (por seguridad)
    inflacion_por_anio = df_anual.groupby("Año")[
        "Inflación total, anual(Dato fin de año)"
    ].mean()

    # Año con mayor inflación
    anio_max = inflacion_por_anio.idxmax()
    valor_max = inflacion_por_anio.max()

    # Año con menor inflación
    anio_min = inflacion_por_anio.idxmin()
    valor_min = inflacion_por_anio.min()

    # Promedio histórico
    promedio = inflacion_por_anio.mean()

    print(f"Año con mayor inflación: {anio_max} ({valor_max:.2f}%)")
    print(f"Año con menor inflación: {anio_min} ({valor_min:.2f}%)")
    print(f"Promedio histórico: {promedio:.2f}%")
    print("\n")