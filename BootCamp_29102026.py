import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

iris = sns.load_dataset("iris")                                                     #   Carga de datos de la BBDD "IRIS"

# Estilo general para mantener una apariencia consistente.
sns.set_theme(                                                                      #   Define el estilo general de Seaborn.
    style = "whitegrid",                                                            #   Usa fondo claro con cuadrícula.
    context = "notebook",                                                           #   Ajusta los tamaños para una visualización en cuaderno.
    palette = "deep",                                                               #   Selecciona una paleta de colores.
    font_scale = 1.0
)
plt.rcParams.update({                                                               #   Permite configurar parámetros generales de Matplotlib.
    "figure.dpi": 110, # Define la resolución de las figuras. Un valor mayor puede producir imágenes más detalladas, aunque también puede aumentar su tamaño
    "axes.titleweight": "bold",                                                     #   Hace que los títulos aparezcan en negrita.
    "axes.titlepad": 12,                                                            #   Define el espacio entre el título y el área del gráfico, en puntos.
    "axes.labelcolor": "#344054",                                                 #   Define el color de las etiquetas de los ejes.
    "axes.titlecolor": "#1D2939",                                                 #   Define el color de los títulos.
    "grid.alpha": 0.22,                                                             #   Hace que la cuadrícula sea tenue, con una transparencia de 0.22.
    "axes.spines.top": False,                                                       #   Oculta el borde superior de los ejes.
    "axes.spines.right": False                                                      #   Oculta el borde derecho de los ejes.
})

#   Varios gráficos en una misma figura
paleta = ["#2A788E", "#E07A5F"]                                                 #   Definiendo la paleta de colores

fig, axes = plt.subplots(1, 2, figsize = (14, 5), sharey = False)                   #   plt.subplots(1, 2): Crea una fila y dos columnas para los gráficos
fig.suptitle("Las medidas de sépalo y pétalo tienen distribuciones distintas",
             fontsize=15, fontweight="bold", x=0.04, ha="left")

sns.histplot(data = iris, x = "sepal_length", kde = True, color = paleta[0],        #   Agrega línea de tendencia, el  [0] indica que es el primer gráfico de la figura.
             alpha=0.75, line_kws={"linewidth": 2.5}, ax=axes[0])
axes[0].axvline(iris["sepal_length"].median(), color="#172B4D", # axes: contiene los espacios individuales donde dibujaremos los gráficos.
                linestyle="--", linewidth=1.5, label="Mediana")
axes[0].set_title("Longitud del sépalo") # ax=axes[0]: indica que este gráfico va en el primer espacio.
axes[0].set_xlabel("Longitud (cm)")
axes[0].set_ylabel("Frecuencia")
axes[0].legend(frameon=False)

sns.histplot(data=iris, x="petal_length", kde=True, color=paleta[1],
             alpha=0.75, line_kws={"linewidth": 2.5}, ax=axes[1])
axes[1].axvline(iris["petal_length"].median(), color="#172B4D", # ax=axes[1]: indica que el segundo gráfico va en el segundo espacio.
                linestyle="--", linewidth=1.5, label="Mediana")
axes[1].set_title("Longitud del pétalo") # set_title(): pone el título de cada gráfico.
axes[1].set_xlabel("Longitud (cm)")
axes[1].set_ylabel("Frecuencia")
axes[1].legend(frameon=False)

sns.despine() # Elimina borde superior derecho
plt.tight_layout() # 	plt.tight_layout(): organiza los espacios para que los títulos y las etiquetas no queden montados.
plt.show() # plt.show(): muestra el resultado.

#   Reto Final
colores = ["#2A788E", "#6A8E7F", "#E07A5F"]

fig, axes = plt.subplots(2, 2, figsize=(14, 7))
fig.suptitle("Exploración de cuatro medidas de Iris",
             fontsize=16, fontweight="bold", x=0.05, ha="left")
#   Histogramas
sns.histplot(data=iris, x="sepal_length", kde=True, color=colores[0], alpha=0.78, ax=axes[0, 0])    #   axes[0, 0] indica que el primer gráfico va en la primera fila y primera columna.
axes[0, 0].set_title("Longitud del sépalo", fontsize=12, fontweight="bold")
axes[0, 0].set_xlabel("Medida (cm)")
axes[0, 0].set_ylabel("Frecuencia")

sns.histplot(data=iris, x="petal_length", kde=True, color=colores[1], alpha=0.78, ax=axes[0, 1])    #   axes[0, 1] indica que el segundo gráfico va en la primera fila y segunda columna.
axes[0, 1].set_title("Longitud del pétalo", fontsize=12, fontweight="bold")
axes[0, 1].set_xlabel("Medida (cm)")
axes[0, 1].set_ylabel("Frecuencia")

#   Gráfico de Dispersión
sns.scatterplot(data=iris, x="sepal_length", y="petal_length", hue="species", palette=colores, ax=axes[1, 0]) #   axes[1, 0] indica que el tercer gráfico va en la segunda fila y primera columna.
axes[1, 0].set_title("Relación entre sépalo y pétalo", fontsize=12, fontweight="bold")

#   Gráfico de Cajas
sns.boxplot(data=iris, x="species", y="sepal_length", hue = 'species', ax=axes[1, 1]) #   axes[1, 1] indica que el cuarto gráfico va en la segunda fila y segunda columna.
axes[1, 1].set_title("Distribución de la longitud del sépalo por especie", fontsize=12, fontweight="bold")

#   Graficando:
sns.despine()
plt.tight_layout()
plt.show()