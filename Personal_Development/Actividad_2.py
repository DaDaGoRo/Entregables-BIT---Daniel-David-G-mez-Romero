#   Impportación de librerías
import pandas as pd                 #   Trabajar con DataFrames
import numpy as np                  #   Trabajar con Arreglos y Cálculos Numéricos (Numeric Python)
import kagglehub                    #   API para carga de información directa desde Kaggle
#   Carga de Data
#   link = https://www.kaggle.com/datasets/joannanplkrk/dirty-data-to-clean-whats-wrong-with-this-dataset"
#   Fue necesario registrarse en Kaggle para poder permitir la descarga y tienen la opción de descarga mediante su API, así que instalé la librería kagglehub
#   pip install kagglehub
#   Ruta donde deseo que se envíe la data descargada
ruta_Download = "P:/Personal/BootCamp in Data Science/Python_Development/Personal_Development/Datasets/Actividad_2"
path_kaggle = kagglehub.dataset_download("joannanplkrk/dirty-data-to-clean-whats-wrong-with-this-dataset", output_dir = ruta_Download)
print("Ruta de los archivos Dataset: ", path_kaggle)
path = "P:/Personal/BootCamp in Data Science/Python_Development/Personal_Development/Datasets/Actividad_2/animal_data_dirty1.csv"
df = pd.read_csv(path, sep = ";")   #   Le indico a Pandas que el sepatador del archiv es ';' y no la ',' tradicional
#   Explorando la carga de información
print("Head: \n", df.head(7))
print("Info: \n", df.info())
print("Describe: \n", df.describe())
print("Valores Nulos: \n", df.isnull().sum())
print("Valores Duplicados: \n", df.duplicated().sum())
"""
  ¿Que veo?
  11 Columnas, 1011 registros, varios valores Not a Number (NaN), Fecha en Formato dd.mm.aaaa, varibale "Observation date" de tipo "str" y no de fecha
  Variable "Weight kg" con pesos de -0.252 & variable "Body Length" cpm longitudes de -19, que ambas no tienen sentido
  Variable "Animal code" no tiene información, todo es NaN.
  La varibale "Animal name" tiene 806 NaN, es demasiado para una BBDD de 1011 registros (79%)
  167 Valores Duplicados
"""
df = df.drop_duplicates()                                       #   Empezaré por eliminar duplicados
print("Valores Duplicados luego del Cambio: \n", df.duplicated().sum())
df.drop(columns = ["Animal code"], inplace = True)              #   Eliminando la variable llamada "Animal code"
print("Head: \n", df.head(7))
print(df["Data compiled by"].value_counts())                    #   Veo que la varible "Data compiled by" está bien con solo 4 posibles valores
#   Tratemos la variable "Observation date" para que se vea como fecha
df["Observation date"] = pd.to_datetime(df["Observation date"], errors = "coerce")  #   Lo logramos pero nos da 391 valores NaT (Not a Time)
#   Comentaré la secuencia de lo que haré para llenar los NaT con la mediana, calculada sin contar los NaT (Seguir los números a modo de pasos):
df["Observation date"] = df["Observation date"].fillna(         #   4. Llenando los NaT con el valor de Pandas de Fecha
    pd.to_datetime(                                             #   3. Pasando el resultado de Numpy a formato fecha con Pandas
        np.nanmedian(df["Observation date"]                     #   1. Sacando la mediana de las fechas sin contar los NaT
                     .astype("int64"))                          #   2. Convierto la fecha en formato numérico para que Numpy la pueda trabajar
    )
)
#   Ahora vamos a revisar ahora variable por variable y tomar decisiones, empezaremos con la variable "Animal type"
print("Animal type: \n", df[df["Animal type"].isna()])          #   Mirando los 19 registros NaN de "Animal type" (Aparecen también los 11 NaN de "Country")
print("Weight kg: \n", df[df["Weight kg"].isna()])              #   Mirando los 20 registros de "Weight" que son los mismos de "Body Lenght", los trataremos igual
print("Gender: \n", df[df["Gender"].isna()])                    #   Mirando los 15 registros de "Gender"

#   Dado que estas variables son Categóricas, voy a imputar esos valores por la Moda (El valor que más se repite en esa variable) y lo haré en ciclo for:
for variable in df[["Animal type", "Country", "Gender"]]:
    print(f"La Moda de la variable {variable} es: ", df[variable].mode()[0])
    df[variable] = df[variable].fillna(df[variable].mode()[0])
#   Tratando los datos que son numéricos, impuntando los NaN con la mediana, pero calculándola sin tener en cuenta los NaN:
#   Revisando ahora los datos de las variables "Latitude" & "Longitude" (Son en total 92):
# print("Latitude & Longitude:\n", df.loc[df["Latitude"].isna(), ["Latitude", "Longitude"]].head(95).to_string(index = True))     #   .to_string(index = True) es para que Pandas no me trunque la visión de los 95 registros del head(95)
for variable in df[["Weight kg", "Body Length cm", "Latitude", "Longitude"]]:
    print(f"La Mediana de la {variable} es: ", np.nanmedian(df[variable]))      #   Sacando la mediana de las variables sin tener en cuenta los NaN
    df[variable] = df[variable].fillna(np.nanmedian(df[variable]))

#   Dado que la variable "Animal name" tiene un 79% de datos faltantes, pasaré los NaN a "Unknown" dado que efectivamente son desconocidos
df["Animal name"] = df["Animal name"].fillna("Unknown")

#   Revisando valores atipicos:
for variable in df[["Weight kg", "Body Length cm"]]:
    q1 = np.percentile(df[variable], 25)
    q3 = np.percentile(df[variable], 75)
    iqr = q3 - q1
    limite_inferior = q1 - 1.5 * iqr
    limite_superior = q3 + 1.5 * iqr
    atipicos = df[
        (df[variable] < limite_inferior) |
        (df[variable] > limite_superior)
    ]
    print(f"Q1 de {variable} es: ", q1)
    print(f"Q3 de {variable} es: ", q3)
    print(f"IQR de {variable} es: ", iqr)
    print(f"Límite Inferior de {variable} es: ", limite_inferior)
    print(f"Límite Superior de {variable} es: ", limite_superior)
    print(f"Valores Atípicos de {variable} son: \n", atipicos)  #   Veo que son 134 y 145, respectivamente en cada variable
    df.loc[df[variable] <= 0, variable] = np.nanmedian(df[variable])    #   Imputando los valores <= 0 por la mediana sin contar los NaN
    """Nota importante: NO cambio los valores grandes de 727, 1100 Kg, dado que veo que son de Bisontes y los bisontes pueden pesar hasta 1350 Kg aproximadamente"""
    # print("Revisando nuevamente los valores menores de 0 luego del cambio:\n", df[(df[variable] <= 0)])

#   El método reset_index() de Pandas restablece el índice del DataFrame con números consecutivos desde 0 hasta el último registro.
df = df.reset_index(drop=True)
#   Verificando nuevamente los valores Nulos luego del tratamiento de datos:
print("Valores Nulos:\n", df.isnull().sum())                    #   Con esto confirmamos que ya no tenemos nulos
#   Verifiquemos que los datos tengan el tipo de datos (dtype) que debería tener:
print("Info luego del cambio:")
df.info()
print("Describe luego de los cambios: \n", df.describe())