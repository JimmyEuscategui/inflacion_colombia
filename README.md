# 📊 Análisis de Inflación en Colombia

Proyecto de análisis de datos enfocado en la evolución histórica de la inflación mensual y anual en Colombia, utilizando Python y buenas prácticas de desarrollo.

---

## 🎯 Objetivo

Analizar y visualizar la evolución de la inflación en Colombia a partir de datos oficiales, realizando:

- Limpieza profesional de datos
- Conversión y tratamiento de series temporales
- Análisis descriptivo
- Visualización comparativa entre inflación mensual y anual

---

## 🛠 Tecnologías utilizadas

- Python 3
- Pandas
- Matplotlib
- VS Code

---

## 📂 Estructura del proyecto

inflacion_colombia/
│
├── data/
│   ├── graficador_series.xlsx
│   └── inflacion_limpia.csv
│
├── src/
│   ├── limpieza.py
│   ├── graficos.py
│   ├── analisis.py
│   └── main.py
|   └── app.py
│
├── reports/
│   └── figures/
│       ├── inflacion_mensual.png
│       ├── inflacion_anual.png
│       └── inflacion_comparacion.png
│
└── README.md

---

## 🧹 Proceso de limpieza

Se realizaron los siguientes pasos:

- Eliminación de filas no correspondientes a datos
- Reemplazo de valores "-" por NaN
- Conversión de fechas a formato datetime
- Conversión de valores con coma decimal a formato numérico
- Ordenamiento por fecha
- Exportación del dataset limpio

---

## 📈 Resultados

Se generaron tres visualizaciones:

1. Inflación mensual
2. Inflación anual (dato fin de año)
3. Comparación mensual vs anual

Estos gráficos permiten observar:

- Mayor volatilidad en la inflación mensual
- Comportamiento más suavizado en la inflación anual
- Episodios históricos de alta inflación

---

## 📊 Análisis automático

El sistema realiza un análisis estadístico automático sobre la inflación anual e identifica:

- Año con mayor inflación histórica
- Año con menor inflación
- Promedio histórico de inflación anual

Ejemplo de salida en consola:

Año con mayor inflación: 1963 (33.60%)  
Año con menor inflación: 2020 (1.61%)  
Promedio histórico: 13.35%

Este análisis permite detectar periodos de alta volatilidad macroeconómica y evaluar el comportamiento histórico de los precios en Colombia.

---

## 🚀 Cómo ejecutar el proyecto

1. Crear entorno virtual
2. Instalar dependencias:
   
   pip install pandas matplotlib openpyxl streamlit

3. Ejecutar:

   python src/main.py

---

## 🌐 Dashboard interactivo

El proyecto incluye una aplicación web desarrollada con Streamlit que permite:

- Filtrar por rango de años
- Seleccionar tipo de inflación
- Visualizar dinámicamente los datos

Para ejecutar:

streamlit run src/app.py

---

## 👨‍💻 Autor

Jimmy Euscategui  
Estudiante de Economía  
Interesado en Data Analysis y programación aplicada a economía