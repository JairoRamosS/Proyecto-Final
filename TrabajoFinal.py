# Ejercicio - Búsqueda de Alojamiento en Airbnb

import pandas as pd
df_airbnb = pd.read_csv("airbnb.csv")

#---------------------------------------------------------------------------------------------------------
#Caso 1 Alicia: Debemos darle 3 alternativas con los siguientes requerimientos
# Habitaciones (bedrooms): Mínimo 2 habitaciones (padres e hijos)
# Puntuación (overll_satisfaction): Mayor a 4.0
# Opiniones (reviews): Más de 10 (reviews > 10)
# Orden: Priorizar la puntuación más alta (overall_satisfaction) y luego el número de críticas más alto
#---------------------------------------------------------------------------------------------------------

# FILTRAMOS LAS PROPIEDADES QUE CUMPLEN LOS REQUISITOS DE ALICIA
opciones_alicia = df_airbnb[(df_airbnb['bedrooms'] >= 2) & (df_airbnb['overall_satisfaction'] > 4.0) & (df_airbnb['reviews'] > 10)]

# ORDENAMOS POR PUNTUACIÓN (MAYOR A MENOR) Y LUEGO POR LAS CRITICAS (MAYOR A MENOR).
opciones_alicia = opciones_alicia.sort_values(by=['overall_satisfaction', 'reviews'], ascending=[False, False])

# MOSTRAMOS LAS 3 MEJORES OPCIONES
print("=== CASO 1: Las 3 mejores alternativas para Alicia son ====\n")
print(opciones_alicia.head(3))

#-----------------------------------------------------------------------------------------------
#Caso 2 Roberto: Roberto quiere comparar su casa con la de su hermana Clara.
# Sus id de sus casas (room_id) son 97503 y 90387 
# El objetivo es crear un DataFrame solo con sus propiedades y guardarlo en un archivo de Excel.
#-------------------------------------------------------------------------------------------------

id_roberto = 97503
id_clara = 90387

# FILTRAMOS LOS DATOS CON LOS IDS PARA OBTENER SOLO LAS PROPIEDADES DE ROBERTO Y CLARA.
df_roberto_clara = df_airbnb[(df_airbnb['room_id'] == id_roberto) | (df_airbnb['room_id'] == id_clara)]

# GUARDAMOS LOS DATOS EN UN ARCHIVO DE EXCEL
df_roberto_clara.to_excel("roberto.xlsx", index=False)

print("\n=== CASO 2: Comparación de casas de Roberto y Clara ====")
print("\nDataFrame con las propiedades de Roberto y Clara:")
print("Archivo 'roberto.xlsx' creado exitosamente...")

#-----------------------------------------------------------------------------------------------
#Caso 3 Diana: Diana busca un alojamiento barato para 3 noches, con un presupuesto total de 50€.
# El objetivo es buscarle las 10 propiedades más baratas, dandole preferencia a aquellas que sean 
# habitaciones compartidas (room_type == Shared room) y que tengan mejor puntuación
#-------------------------------------------------------------------------------------------------

# EL PRESUPUESTO DE DIANA ES DE 50€ PARA 3 NOCHES
precio_maximo_por_noche = 50 / 3

# FILTRAMOS LAS PROPIEDADES QUE CUMPLAN CON EL PRESUPUESTO DE DIANA
opciones_diana = df_airbnb[df_airbnb['price'] <= precio_maximo_por_noche].copy()

# DEFINIMOS EL ORDEN DE PREFERENCIA DE DIANA (HABITACIONES COMPARTIDAS PRIMERO "SHARED ROOM")
orden_deseado = ['Shared room', 'Private room', 'Entire home/apt']

# CONVERTIMOS LA COLUMNA 'ROOM_TYPE' A UN TIPO CATEGÓRICO PARA APLICAR EL ORDEN REQUERIOD
opciones_diana['room_type'] = pd.Categorical(opciones_diana['room_type'], categories=orden_deseado, ordered=True)

# ORDENAMOS LOS RESULTADOS SEGÚN EL ORDEN DEFINIDO.
opciones_diana_ordenadas = opciones_diana.sort_values(by=['room_type', 'overall_satisfaction'], ascending=[True, False])

# MOSTRAMOS LAS 10 OPCIONES QUE DIANA REQUIERE
print("\n=== CASO 3: Diana quiere pasar 3 noches con un presupuesto de 50€ ====")
print("Las 10 opciones más baratas y preferibles para Diana son: \n")
print(opciones_diana_ordenadas.head(10))