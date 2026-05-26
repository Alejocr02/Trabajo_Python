# TALLER: LIMPIEZA DE DATOS CON PYTHON Y PANDAS
# Basado en el tutorial: TUTORIAL: LIMPIEZA DE DATOS CON PYTHON Y PANDAS

# =============================================================================
# 1. El problema del negocio
# =============================================================================

'''
Una entidad bancaria contrata a una empresa de marketing encargada de contactar 
telefónicamente a posibles clientes para determinar si están interesados o no en 
adquirir un certificado de depósito a término con el banco.

¿Qué perfil tienen los clientes con mayor potencial de conversión?
'''

# =============================================================================
# 2. Importar librerías
# =============================================================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# =============================================================================
# 3. Una primera mirada al dataset
# =============================================================================

# Lectura del dataset
ruta = r"c:\Users\NITRO\TrabajoPython\dataset_banco.csv"
data = pd.read_csv(ruta)

print("Shape del dataset original:")
print(data.shape)
print("\nPrimeras filas:")
print(data.head())
print("\nInformación del dataset:")
print(data.info())

# =============================================================================
# 4. LIMPIEZA DE DATOS
# =============================================================================

# 4.1 Datos faltantes
# ============================================================
print("\n" + "="*70)
print("4.1 DATOS FALTANTES")
print("="*70)

print(f'\nTamaño del set antes de eliminar datos faltantes: {data.shape}')
data.dropna(inplace=True)
print(f'Tamaño del set después de eliminar datos faltantes: {data.shape}')
print("\nInformación después de eliminar NaN:")
print(data.info())

# 4.2 Columnas irrelevantes
# ============================================================r5
print("\n" + "="*70)
print("4.2 COLUMNAS IRRELEVANTES")
print("="*70)

# Verificar cantidad de subniveles en columnas categóricas
cols_cat = ['job', 'marital', 'education', 'default', 'housing',
            'loan', 'contact', 'month', 'poutcome', 'y']

print("\nNúmero de subniveles en columnas categóricas:")
for col in cols_cat:
    print(f'  Columna {col}: {data[col].nunique()} subniveles')

# Verificar columnas numéricas
print("\nEstadísticas de columnas numéricas:")
print(data.describe())

print("\nTodas las columnas son relevantes. No se elimina ninguna.")

# 4.3 Filas repetidas
# ============================================================
print("\n" + "="*70)
print("4.3 FILAS REPETIDAS")
print("="*70)

print(f'Tamaño del set antes de eliminar las filas repetidas: {data.shape}')
data.drop_duplicates(inplace=True)
print(f'Tamaño del set después de eliminar las filas repetidas: {data.shape}')

# 4.4 Outliers en las variables numéricas
# ============================================================
print("\n" + "="*70)
print("4.4 OUTLIERS EN VARIABLES NUMÉRICAS")
print("="*70)

cols_num = ['age', 'balance', 'day', 'duration', 'campaign',
            'pdays', 'previous']

print("\nGenerando gráficos de boxplot para variables numéricas...")

fig, ax = plt.subplots(nrows=7, ncols=1, figsize=(8, 30))
fig.subplots_adjust(hspace=0.5)

for i, col in enumerate(cols_num):
    sns.boxplot(x=col, data=data, ax=ax[i])
    ax[i].set_title(col)

plt.savefig(r"c:\Users\NITRO\TrabajoPython\boxplots_antes.png", dpi=100, bbox_inches='tight')
print("Gráficos guardados como 'boxplots_antes.png'")
plt.close()

# Observaciones y eliminación de outliers
print("\nObservaciones sobre outliers:")
print("- 'age': hay sujetos con edades mucho mayores a 100 años")
print("- 'duration': hay valores negativos")
print("- 'previous': hay un valor extremadamente alto (cercano a 300)")

# Eliminar filas con "age" > 100
print(f'\nTamaño del set antes de eliminar registros de edad: {data.shape}')
data = data[data['age'] <= 100]
print(f'Tamaño del set después de eliminar registros de edad: {data.shape}')

# Eliminar filas con "duration" < 0
print(f'\nTamaño del set antes de eliminar registros de duración: {data.shape}')
data = data[data['duration'] > 0]
print(f'Tamaño del set después de eliminar registros de duración: {data.shape}')

# Eliminar filas con "previous" > 100
print(f'\nTamaño del set antes de eliminar registros de previous: {data.shape}')
data = data[data['previous'] <= 100]
print(f'Tamaño del set después de eliminar registros de previous: {data.shape}')

# 4.5 Errores tipográficos en variables categóricas
# ============================================================
print("\n" + "="*70)
print("4.5 ERRORES TIPOGRÁFICOS EN VARIABLES CATEGÓRICAS")
print("="*70)

# Graficar subniveles ANTES de unificar
print("\nGenerando gráficos de conteo ANTES de unificar...")

fig, ax = plt.subplots(nrows=10, ncols=1, figsize=(10, 30))
fig.subplots_adjust(hspace=1)

for i, col in enumerate(cols_cat):
    sns.countplot(x=col, data=data, ax=ax[i])
    ax[i].set_title(col)
    ax[i].set_xticklabels(ax[i].get_xticklabels(), rotation=30)

plt.savefig(r"c:\Users\NITRO\TrabajoPython\countplots_antes.png", dpi=100, bbox_inches='tight')
print("Gráficos guardados como 'countplots_antes.png'")
plt.close()

# Unificar a minúsculas
print("\nUnificando a minúsculas...")
for column in data.columns:
    if column in cols_cat:
        data[column] = data[column].str.lower()

print("Listo. Generando gráficos después de unificar a minúsculas...")

fig, ax = plt.subplots(nrows=10, ncols=1, figsize=(10, 30))
fig.subplots_adjust(hspace=1)

for i, col in enumerate(cols_cat):
    sns.countplot(x=col, data=data, ax=ax[i])
    ax[i].set_title(col)
    ax[i].set_xticklabels(ax[i].get_xticklabels(), rotation=30)

plt.savefig(r"c:\Users\NITRO\TrabajoPython\countplots_despues_minusculas.png", dpi=100, bbox_inches='tight')
print("Gráficos guardados como 'countplots_despues_minusculas.png'")
plt.close()

# Unificaciones específicas
print("\n--- Unificaciones específicas ---")

# job: unificar 'admin.' y 'administrative'
print("\nJob - valores únicos antes:")
print(data['job'].unique())
data['job'] = data['job'].str.replace('admin.', 'administrative', regex=False)
print("Job - valores únicos después:")
print(data['job'].unique())

# marital: unificar 'div.' y 'divorced'
print("\nMarital - valores únicos antes:")
print(data['marital'].unique())
data['marital'] = data['marital'].str.replace('div.', 'divorced', regex=False)
print("Marital - valores únicos después:")
print(data['marital'].unique())

# education: unificar 'sec.' y 'secondary', 'unk' y 'unknown'
print("\nEducation - valores únicos antes:")
print(data['education'].unique())
data['education'] = data['education'].str.replace('sec.', 'secondary', regex=False)
data.loc[data['education'] == 'unk', 'education'] = 'unknown'
print("Education - valores únicos después:")
print(data['education'].unique())

# contact: unificar 'telephone' y 'phone', 'mobile' y 'cellular'
print("\nContact - valores únicos antes:")
print(data['contact'].unique())
data.loc[data['contact'] == 'phone', 'contact'] = 'telephone'
data.loc[data['contact'] == 'mobile', 'contact'] = 'cellular'
print("Contact - valores únicos después:")
print(data['contact'].unique())

# poutcome: unificar 'unk' y 'unknown'
print("\nPoutcome - valores únicos antes:")
print(data['poutcome'].unique())
data.loc[data['poutcome'] == 'unk', 'poutcome'] = 'unknown'
print("Poutcome - valores únicos después:")
print(data['poutcome'].unique())

# =============================================================================
# 5. RESUMEN FINAL
# =============================================================================

print("\n" + "="*70)
print("RESUMEN FINAL")
print("="*70)
print(f"\nShape final del dataset: {data.shape}")
print("\nOriginalmente tenía 45.215 registros y 17 columnas.")
print("El dataset resultante tiene {} filas y {} columnas".format(data.shape[0], data.shape[1]))
print("Registros eliminados: {}".format(45215 - data.shape[0]))

print("\nInformación final del dataset:")
print(data.info())

print("\nPrimeras filas del dataset limpio:")
print(data.head(10))

# =============================================================================
# 6. Guardar el dataset limpio
# =============================================================================

print("\n" + "="*70)
print("GUARDAR DATASET LIMPIO")
print("="*70)

ruta_salida = r"c:\Users\NITRO\TrabajoPython\dataset_banco_limpio.csv"
data.to_csv(ruta_salida, index=False)
print(f"\nDataset limpio guardado en: {ruta_salida}")

print("\n" + "="*70)
print("¡LIMPIEZA DE DATOS COMPLETADA EXITOSAMENTE!")
print("="*70)
