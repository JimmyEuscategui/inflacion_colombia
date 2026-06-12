import matplotlib.pyplot as plt

def graficar_inflacion(df):
    plt.figure()
    plt.plot(df["Fecha"], df["Inflación total(Dato fin de mes)"])
    plt.title("Inflación mensual en Colombia\n (Dato fin de mes)")
    plt.xlabel("Fecha")
    plt.ylabel("Inflación (%)")
    plt.xticks(rotation=45)
    plt.savefig("reports/figures/inflacion_mensual.png", bbox_inches="tight")
    plt.show()

def graficar_inflacion_anual(df):
    # Filtrar solo donde exista dato anual
    df_anual = df[df["Inflación total, anual(Dato fin de año)"].notna()]

    plt.figure()
    plt.plot(
        df_anual["Fecha"],
        df_anual["Inflación total, anual(Dato fin de año)"]
    )
    
    plt.title("Inflación anual en Colombia\n(Dato a fin de año)")
    plt.xlabel("Fecha")
    plt.ylabel("Inflación anual (%)")
    plt.xticks(rotation=45)
    
    plt.savefig(
        "reports/figures/inflacion_anual.png",
        bbox_inches="tight"
    )
    
    plt.show()

def graficar_comparacion(df):

    # Filtrar solo datos anuales existentes
    df_anual = df[df["Inflación total, anual(Dato fin de año)"].notna()]

    plt.style.use("seaborn-v0_8")

    # Línea mensual
    plt.plot(
        df["Fecha"],
        df["Inflación total(Dato fin de mes)"],
        label="Inflación mensual"
    )

    # Línea anual
    plt.plot(
        df_anual["Fecha"],
        df_anual["Inflación total, anual(Dato fin de año)"],
        marker="o",
        linestyle="--",
        label="Inflación anual"
    )

    plt.title("Inflación mensual vs anual en Colombia")
    plt.xlabel("Fecha")
    plt.ylabel("Inflación (%)")
    plt.xticks(rotation=45)

    plt.legend()

    plt.savefig(
        "reports/figures/inflacion_comparacion.png",
        bbox_inches="tight"
    )

    plt.show()