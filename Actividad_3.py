#   Importación de librerías
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import kagglehub

#   Presentación
print("Actividad 3: Taller de Análisis de Datos (EDA)")
print("Nombre del estudiante: Daniel David Gómez")

#   Carga de Data
#   link = "https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce"
#   Fue necesario registrarse en Kaggle (con mi cuenta de Gmail) para poder permitir la descarga y tienen la opción de descarga mediante su API, así que instalé 
#   la librería kagglehub.
#   pip install kagglehub

#   Ruta donde deseo que se envíe la data descargada
ruta_Download = "P:/Personal/BootCamp in Data Science/Python_Development/Personal_Development/Datasets/Actividad_3"
path_kaggle = kagglehub.dataset_download("olistbr/brazilian-ecommerce", output_dir = ruta_Download)
print("Ruta de los archivos Dataset: ", path_kaggle)
"""
Lo que dice el Dataset de Kaggle sobre la descripción de esta información es: 

This dataset has information about the customer and its location. Use it to identify unique customers in the orders dataset and to find the orders delivery 
location.
At our system each order is assigned to a unique customer_id. This means that the same customer will get different ids for different orders. The purpose of 
having a customer_unique_id on the dataset is to allow you to identify customers that made repurchases at the store. Otherwise you would find that each order 
had a different customer associated with.

Esto nos da una idea de que el customerID es único para cada cliente, pero que el mismo cliente puede tener diferentes IDs en diferentes pedidos. Por lo tanto, 
el customer_unique_id nos permite identificar a los clientes que realizaron compras repetidas en la tienda. De lo contrario, encontraríamos que cada pedido tenía 
un cliente diferente asociado.

Con esta información, me he planteo las siguientes preguntas de investigación:
1. ¿Cuál es el promedio de pedidos por cliente?
2. ¿Cuál es el promedio de ingresos por cliente?
3. ¿Cuál es el producto más vendido?
4. ¿Cuál es el mejor vendedor?
5. ¿Cuál es la categoría de producto más vendida?

Analizando las llaves de los diferentes archivos, veo relación entre ellos mediante las "key", por lo que he seleccionado los siguientes archivos descargados 
de Kaggle:
1. olist_orders_dataset.csv
2. olist_customers_dataset.csv
3. olist_order_payments_dataset.csv
4. olist_order_items_dataset.csv
5. olist_products_dataset.csv
"""

#   Carga de los archivos seleccionados
path1 = 'P:/Personal/BootCamp in Data Science/Python_Development/Personal_Development/Datasets/Actividad_3/olist_orders_dataset.csv'
path2 = 'P:/Personal/BootCamp in Data Science/Python_Development/Personal_Development/Datasets/Actividad_3/olist_customers_dataset.csv'
path3 = 'P:/Personal/BootCamp in Data Science/Python_Development/Personal_Development/Datasets/Actividad_3/olist_order_payments_dataset.csv'
path4 = 'P:/Personal/BootCamp in Data Science/Python_Development/Personal_Development/Datasets/Actividad_3/olist_order_items_dataset.csv'
path5 = 'P:/Personal/BootCamp in Data Science/Python_Development/Personal_Development/Datasets/Actividad_3/olist_products_dataset.csv'

df_orders = pd.read_csv(path1)
df_customers = pd.read_csv(path2)
df_payments = pd.read_csv(path3)
df_items = pd.read_csv(path4)
df_products = pd.read_csv(path5)

#   Explorando la información

print("DataFrame Orders: \n", df_orders.head(5))
df_orders.info()
print(df_orders.describe())
print(df_orders.isna().sum().to_frame("valores_faltantes Orders"))
print("DataFrame Customers: \n", df_customers.head(5))
df_customers.info()
print(df_customers.describe())
print(df_customers.isna().sum().to_frame("valores_faltantes Customers"))
print("DataFrame Payments: \n", df_payments.head(5))
df_payments.info()
print(df_payments.describe())
print(df_payments.isna().sum().to_frame("valores_faltantes Payments"))
print("DataFrame Items: \n", df_items.head(5))
df_items.info()
print(df_items.describe())
print(df_items.isna().sum().to_frame("valores_faltantes Items"))
print("DataFrame Products: \n", df_products.head(5))
df_products.info()
print(df_products.describe())
print(df_products.isna().sum().to_frame("valores_faltantes Products"))

#   Análisis de los DataFrames para responder las preguntas de investigación

"""
1. Orders:
Me quedaré con las columnas: order_id, customer_id, order_status y order_purchase_timestamp. El resto de las columnas no me aportan información relevante para 
responder las preguntas de investigación.

2. Customers:
Me quedaré con las columnas: customer_id, customer_unique_id y customer_zip_code_prefix. El resto de las columnas no me aportan información relevante para
responder las preguntas de investigación.

3. Payments:
Me quedaré con las columnas: order_id, payment_type, payment_installments (coutas) y payment_value. Payment_sequential no me aporta información relevante para 
responder las preguntas de investigación.

4. Items:
Me quedaré con las columnas: order_id, product_id, seller_id y price. El resto de las columnas no me aportan información relevante para responder las preguntas 
de investigación.

5. Products:
Me quedaré con las columnas: product_id y product_category_name. El resto de las columnas no me aportan información relevante para responder las preguntas de 
investigación.
"""

#   Eliminando las columnas que no aportan información relevante para responder las preguntas de investigación
df_orders.drop(columns = ['order_approved_at', 'order_delivered_carrier_date', 'order_delivered_customer_date', 'order_estimated_delivery_date'], inplace = True)
df_customers.drop(columns = ['customer_city', 'customer_state'], inplace = True)
df_payments.drop(columns = ['payment_sequential'], inplace = True)
df_items.drop(columns = ['order_item_id', 'shipping_limit_date', 'freight_value'], inplace = True)
df_products.drop(columns = ['product_name_lenght', 'product_description_lenght', 'product_photos_qty', 'product_weight_g', 'product_length_cm', 
                            'product_height_cm', 'product_width_cm'], inplace = True)

#   Voy a eliminar los duplicados de los DataFrames:
df_orders.drop_duplicates(inplace = True)
df_customers.drop_duplicates(inplace = True)
df_payments.drop_duplicates(inplace = True)
df_items.drop_duplicates(inplace = True)
df_products.drop_duplicates(inplace = True)

# Tengo 610 valores faltantes en el DataFrame de "Products", por lo que a revisar en porcentaje, eso cuanto suma:
porce_faltantes = (df_products.isna().mean().mul(100).round(2))
print(porce_faltantes.to_frame("porcentaje_faltante")) 
#    Representa tan solo el 1.85 % de los datos del DataFrame, por lo que es un porcentaje bajo y no afectará el análisis de los datos, así que eliminaré:
df_products.dropna(inplace = True)

#   Limpiando DataFrame por DataFrame

#   1. DataFrame de Orders
#   Veo que el Order_purchase_timestamp es un objeto, así que lo convertiré a tipo fecha:
df_orders['order_purchase_timestamp'] = pd.to_datetime(df_orders['order_purchase_timestamp'], format = '%Y-%m-%d %H:%M:%S')
print(df_orders['order_purchase_timestamp'].head(5))
#   Asegurándome de que "order_status" Quede en mayúscula la primera letra y el resto en minúscula, además de eliminar los espacios en blanco:
df_orders['order_status'] = df_orders['order_status'].str.strip().str.title()
df_orders = df_orders.reset_index(drop = True)

#   2. DataFrame de Customers
#   Veo que todo está bien, asi que continuaré con el siguiente DataFrame
df_customers = df_customers.reset_index(drop = True)

#   3. DataFrame de Payments
#   Asegurándome de que "payment_type" Quede en mayúscula la primera letra y el resto en minúscula, además de eliminar los espacios en blanco:
df_payments['payment_type'] = df_payments['payment_type'].str.strip().str.title()
df_payments = df_payments.reset_index(drop = True)

#   4. DataFrame de Items
#   Veo que todo está bien, asi que continuaré con el siguiente DataFrame
df_items = df_items.reset_index(drop = True)

#   5. DataFrame de Products
#   Asegurándome de que "product_category_name" Quede en mayúscula la primera letra y el resto en minúscula, además de eliminar los espacios en blanco:
df_products['product_category_name'] = df_products['product_category_name'].str.strip().str.title()
df_products = df_products.reset_index(drop = True)

#   Revisión de que los cambios se hayan realizado correctamente -> Como quedaron bien, comento esas líneas de código
# df_orders.info()
# df_customers.info()
# df_payments.info()
# df_items.info()
# df_products.info()

#   Análisis univariado
plt.figure(figsize = (10, 6))
#   Histograma de la columna "order_purchase_timestamp" del DataFrame de Orders
sns.histplot(data = df_orders, x = 'order_purchase_timestamp', bins = 30, kde = True)
plt.xlabel('Timestamp de Compra')
plt.ylabel('Frecuencia')
plt.title('Distribución de las Compras por Timestamp')
plt.show()

"""
¿Qué significa esto? Que la mayoría de las compras se concentran en los años 2017 y 2018, lo que indica que la empresa tuvo un crecimiento significativo en ese 
período. Sin embargo, también se observa una disminución en el número de compras a partir de 2019, lo que podría indicar una disminución en la demanda o una mayor 
competencia en el mercado. Es importante tener en cuenta estos patrones al analizar los datos y considerar su impacto en los resultados del análisis.
"""

#   Boxplot de la columna "payment_value" del DataFrame de Payments
plt.figure(figsize = (10, 6))
sns.boxplot(data = df_payments, x = 'payment_value')
plt.xlabel('Valor de Pago')
plt.title('Boxplot del Valor de Pago')
plt.show()

"""
¿Qué significa esto? Que la mayoría de los pagos se concentran en valores bajos, pero hay algunos pagos que son muy altos, lo que indica la presencia de valores 
atípicos. Aunque no necesariamente estén mal, ya que pueden ser pagos de productos de alto valor. Sin embargo, es importante tener en cuenta estos valores atípicos 
al analizar los datos y considerar su impacto en los resultados del análisis. En este caso, no eliminaré los valores atípicos, ya que pueden ser pagos legítimos 
de productos de alto valor y podrían ser relevantes para el análisis de los datos. Además, eliminar los valores atípicos podría sesgar los resultados y no reflejar
la realidad del negocio.
"""

#   Respondiendo las preguntas de investigación:
print("\nRespondiendo las preguntas de investigación:\n")
#   1. ¿Cuál es el promedio de pedidos por cliente?
print("1. ¿Cuál es el promedio de pedidos por cliente?\n")
#   Para responder esta pregunta, primero debo unir los DataFrames de "Orders" y "Customers" mediante la columna "customer_id", ya que es la llave que 
#   relaciona ambos DataFrames:
df1 = df_orders.merge(df_customers, on = 'customer_id', how = 'left')
#   print("Merge de las tablas Orders y Customers realizado correctamente.\n", df1.head(7))
#   print(df1['customer_unique_id'].unique().shape[0])     #   -> Me dan 96096 Clientes únicos, por lo que ahora puedo calcular el promedio de pedidos por cliente:
#   print(df1['customer_id'].unique().shape[0])            #   -> Me dan 99441 "Clientes"
"""
¿Que significa esto? Que hay clientes que han realizado más de un pedido, por lo que el promedio de pedidos por cliente es mayor a 1. Esto es lo que se espera, 
ya que es común que los clientes realicen múltiples pedidos a lo largo del tiempo. Por lo que debo usar la columna "customer_unique_id" para calcular el promedio 
de pedidos por cliente, ya que esta columna identifica a los clientes que realizaron compras de manera única, mientras que la columna "customer_id" puede tener 
múltiples registros para el mismo cliente debido a que cada pedido tiene un ID de cliente diferente.
"""

promedio_pedidos_por_cliente = df1['order_id'].nunique() / df1['customer_unique_id'].nunique()  #   munique() cuenta el número de valores únicos en una columna,
                                                                                                #   unique() devuelve un array de valores únicos en una columna.
print(f"\nEl promedio de pedidos por cliente es: {promedio_pedidos_por_cliente:.2f}")           #   Entregando el promedio con 2 decimales de precisión.

print("\n2. ¿Cuál es el promedio de ingresos por cliente?\n")
#   Para responder esta pregunta, primero debo unir los DataFrames de "Payments" y "Customers"; sin embargo, dado que el DataFrame"Customer", no cuenta con 
#   el campo "customer_id", no puedo unirlos directamente mediante la columna "order_id", por lo que usaré el DataFrame "df1" en el que está unidos los DataFrames 
#   de "Orders" y "Customers" mediante la columna "customer_id", luego unir el resultado con el DataFrame de "Payments" mediante la columna "order_id":
df2 = df1.merge(df_payments, on = 'order_id', how = 'left')
#   print("Merge de las tablas Payments y Customers realizado correctamente.\n", df2.head(7))
#   Agrupando por "customer_unique_id" y sumando los ingresos de cada cliente, luego calculo el promedio de ingresos por cliente.
promedio_ingresos_por_cliente = df2.groupby('customer_unique_id')['payment_value'].sum().mean()
print(f"\nEl promedio de ingresos por cliente es: {promedio_ingresos_por_cliente:.2f}")

print("\n3. ¿Cuál es el producto más vendido?\n")
#   Para responder esta pregunta, primero debo unir los DataFrames de "Items" y "Products" mediante la columna "product_id", ya que es la llave que relaciona 
#   ambos DataFrames:
df3 = df_items.merge(df_products, on = 'product_id', how = 'left')
#   print("Merge de las tablas Items y Products realizado correctamente.\n", df3.head(7))
#   Agrupando por "product_id" y sumando la cantidad de productos vendidos, luego ordeno de mayor a menor y selecciono el primer producto:
producto_mas_vendido = df3.groupby('product_id')['price'].count().sort_values(ascending = False).head(1)
print(f"\nEl producto más vendido es: {producto_mas_vendido.index[0]} con un total de {producto_mas_vendido.values[0]} unidades vendidas.")

print("\n4. ¿Cuál es el mejor vendedor?\n")
#   Para responder esta pregunta, primero debo unir los DataFrames de "Items" y "Orders" mediante la columna "order_id", ya que es la llave que relaciona ambos 
#   DataFrames:
df4 = df_items.merge(df_orders, on = 'order_id', how = 'left')
#   print("Merge de las tablas Items y Orders realizado correctamente.\n", df4.head(7))
#   Agrupando por "seller_id" y sumando la cantidad de productos vendidos, luego ordeno de mayor a menor y selecciono el primer vendedor:
mejor_vendedor = df4.groupby('seller_id')['price'].count().sort_values(ascending = False).head(1)
print(f"\nEl mejor vendedor es: {mejor_vendedor.index[0]} con un total de {mejor_vendedor.values[0]} unidades vendidas.") 

print("\n5. ¿Cuál es la categoría de producto más vendida?\n")
#   Para responder esta pregunta, primero debo unir los DataFrames de "Items" y "Products" mediante la columna "product_id", ya que es la llave que relaciona ambos
#   DataFrames:
df5 = df_items.merge(df_products, on = 'product_id', how = 'left')
#   print("Merge de las tablas Items y Products realizado correctamente.\n", df5.head(7))
#   Agrupando por "product_category_name" y sumando la cantidad de productos vendidos, luego ordeno de mayor a menor y selecciono la primera categoría:
categoria_mas_vendida = df5.groupby('product_category_name')['price'].count().sort_values(ascending = False).head(1)
print(f"\nLa categoría de producto más vendida es: {categoria_mas_vendida.index[0]} con un total de {categoria_mas_vendida.values[0]} unidades vendidas.")  