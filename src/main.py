from limpieza import cargar_y_limpiar
from graficos import (
    graficar_inflacion,
    graficar_inflacion_anual,
    graficar_comparacion
)
from analisis import analizar_inflacion
import os

def main():

    os.makedirs("reports/figures", exist_ok=True)

    df = cargar_y_limpiar("data/graficador_series.xlsx")

    # Guardar base limpia
    df.to_csv("data/inflacion_limpia.csv", index=False)

    # Análisis
    analizar_inflacion(df)

    # Gráficos
    graficar_inflacion(df)
    graficar_inflacion_anual(df)
    graficar_comparacion(df)


if __name__ == "__main__":
    main()