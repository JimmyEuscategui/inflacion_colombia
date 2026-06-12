import streamlit as st
import pandas as pd
from limpieza import cargar_y_limpiar

# Configuración inicial
st.set_page_config(page_title="Inflación Colombia", layout="wide")

st.title("Dashboard de Inflación en Colombia")

# Cargar datos
df = cargar_y_limpiar("data/graficador_series.xlsx")

# Crear columna año
df["Año"] = df["Fecha"].dt.year

# Sidebar
st.sidebar.header("Filtros")

anio_min = int(df["Año"].min())
anio_max = int(df["Año"].max())

rango_anios = st.sidebar.slider(
    "Selecciona rango de años",
    anio_min,
    anio_max,
    (anio_min, anio_max)
)

tipo_inflacion = st.sidebar.selectbox(
    "Tipo de inflación",
    ["Mensual", "Anual", "Comparación"]
)

# Filtrar por año
df_filtrado = df[
    (df["Año"] >= rango_anios[0]) &
    (df["Año"] <= rango_anios[1])
]

# Mostrar gráfico
st.subheader("Indicadores del período seleccionado")

if tipo_inflacion == "Mensual":

    serie = df_filtrado["Inflación total(Dato fin de mes)"].dropna()

elif tipo_inflacion == "Anual":

    df_anual = df_filtrado[
        df_filtrado["Inflación total, anual(Dato fin de año)"].notna()
    ]
    serie = df_anual["Inflación total, anual(Dato fin de año)"]

else:  # Comparación
    serie = df_filtrado["Inflación total(Dato fin de mes)"].dropna()


# KPIs
col1, col2, col3 = st.columns(3)

col1.metric("Promedio", f"{serie.mean():.2f}%")
col2.metric("Máximo", f"{serie.max():.2f}%")
col3.metric("Mínimo", f"{serie.min():.2f}%")

st.markdown("---")
st.subheader("Visualización")

# Promedio histórico total
if tipo_inflacion == "Mensual":
    promedio_historico = df["Inflación total(Dato fin de mes)"].dropna().mean()

elif tipo_inflacion == "Anual":
    promedio_historico = df[
        df["Inflación total, anual(Dato fin de año)"].notna()
    ]["Inflación total, anual(Dato fin de año)"].mean()

else:
    promedio_historico = df["Inflación total(Dato fin de mes)"].dropna().mean()


if serie.mean() > promedio_historico:
    st.warning(
        "El período seleccionado presenta una inflación "
        "superior al promedio histórico, indicando un entorno "
        "de mayor presión inflacionaria."
    )

elif serie.mean() < promedio_historico:
    st.success(
        "El período seleccionado presenta una inflación "
        "inferior al promedio histórico, indicando un entorno "
        "de mayor estabilidad de precios."
    )

else:
    st.info(
        "El período seleccionado presenta una inflación "
        "similar al promedio histórico."
    )

# Gráficos
if tipo_inflacion == "Mensual":

    st.line_chart(
        df_filtrado.set_index("Fecha")[
            "Inflación total(Dato fin de mes)"
        ]
    )

elif tipo_inflacion == "Anual":

    st.line_chart(
        df_anual.set_index("Fecha")[
            "Inflación total, anual(Dato fin de año)"
        ]
    )

else:

    st.line_chart(
        df_filtrado.set_index("Fecha")[
            "Inflación total(Dato fin de mes)"
        ]
    )

    st.line_chart(
        df_anual.set_index("Fecha")[
            "Inflación total, anual(Dato fin de año)"
        ]
    )

st.markdown("---")
st.write("Desarrollado por Jimmy Euscategui")