import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# =============================================================================
# PREPARACIÓN DE LOS DATOS
# =============================================================================

# 1. Cargamos el archivo de Excel. (Asegúrate que el nombre sea el correcto)
# Usamos pandas (pd) que es la mejor herramienta para manejar tablas.
nombre_archivo = 'Dataset_Ejercicio_Límites_de_Control.xlsx'
df = pd.read_excel(nombre_archivo)

# 2. Limpieza de datos:
# Quitamos los estados que no tienen sueldo (como CDMX y Morelos) usando dropna()
df = df.dropna(subset=['Monthly Wage'])

# Como los datos vienen de Data México, a veces los decimales vienen con coma.
# Esta línea asegura que Python los entienda como números reales (floats) con punto decimal.
df['Monthly Wage'] = df['Monthly Wage'].astype(str).str.replace(',', '.').astype(float)

# Ordenamos los datos de menor a mayor salario (esto es vital para hacer bien los cuartiles)
# y reiniciamos el índice para que empiece a contar desde el 0 de forma ordenada.
df = df.sort_values(by='Monthly Wage').reset_index(drop=True)

# =============================================================================
# PUNTO 1: HISTOGRAMA Y CUARTILES
# =============================================================================
print("--- PUNTO 1: CUARTILES ---")

# A) Elaborar el histograma
plt.figure(figsize=(10, 6))
plt.hist(df['Monthly Wage'], bins=10, color='skyblue', edgecolor='black')
plt.title('Histograma de los Salarios')
plt.xlabel('Salario Mensual')
plt.ylabel('Frecuencia (Cantidad de Estados)')
plt.grid(axis='y', alpha=0.75)
plt.show() # Muestra la gráfica

# B) Dividir en 4 cuartiles de igual dimensión
# pd.qcut divide los datos en 'q' partes iguales
df['Cuartil'] = pd.qcut(df['Monthly Wage'], q=4, labels=['Q1', 'Q2', 'Q3', 'Q4'])

# C) Identificar número de elemento y salario al inicio y fin de cada cuartil
# Agrupamos por cuartil para sacar el primer y último registro de cada uno
for cuartil in ['Q1', 'Q2', 'Q3', 'Q4']:
    datos_cuartil = df[df['Cuartil'] == cuartil]
    
    # El "número de elemento" será su posición (índice) original + 1 (para que sea más humano, empezando en 1)
    primer_elemento = datos_cuartil.index[0] + 1
    ultimo_elemento = datos_cuartil.index[-1] + 1
    
    salario_inicial = datos_cuartil['Monthly Wage'].iloc[0]
    salario_final = datos_cuartil['Monthly Wage'].iloc[-1]
    
    print(f"{cuartil}:")
    print(f"  Inicio -> Elemento No. {primer_elemento} | Salario: ${salario_inicial:,.2f}")
    print(f"  Fin    -> Elemento No. {ultimo_elemento} | Salario: ${salario_final:,.2f}\n")

# =============================================================================
# PUNTO 2: MEDIA, VARIANZA, DESVIACIÓN ESTÁNDAR Y ESTADO MÁS CERCANO
# =============================================================================
print("--- PUNTO 2: ESTADÍSTICA BÁSICA ---")

media = df['Monthly Wage'].mean()
varianza = df['Monthly Wage'].var() # Varianza muestral
desviacion_std = df['Monthly Wage'].std()

print(f"Media: ${media:,.2f}")
print(f"Varianza: {varianza:,.2f}")
print(f"Desviación Estándar: ${desviacion_std:,.2f}\n")

# Para encontrar el estado más cercano a la media:
# 1. Calculamos la diferencia absoluta entre el salario de cada estado y la media
df['Diferencia_vs_Media'] = abs(df['Monthly Wage'] - media)

# 2. Buscamos el índice del estado que tenga la menor diferencia (el más cercano)
indice_mas_cercano = df['Diferencia_vs_Media'].idxmin()
estado_mas_cercano = df.loc[indice_mas_cercano, 'State ID State']
salario_mas_cercano = df.loc[indice_mas_cercano, 'Monthly Wage']

print(f"El estado con el salario más cercano a la media es: {estado_mas_cercano} con ${salario_mas_cercano:,.2f}\n")

# =============================================================================
# PUNTO 3: LÍMITES DE CONTROL (1, 2 y 3 Desviaciones Estándar)
# =============================================================================
print("--- PUNTO 3: LÍMITES DE CONTROL ---")

# Calculamos los Límites de Control Superior (LCS) e Inferior (LCI)
for i in [1, 2, 3]:
    LCS = media + (i * desviacion_std)
    LCI = media - (i * desviacion_std)
    print(f"Limites a {i} desviación(es) estándar:")
    print(f"  Límite de Control Inferior (LCI): ${LCI:,.2f}")
    print(f"  Límite de Control Superior (LCS): ${LCS:,.2f}\n")

# =============================================================================
# PUNTO 4: GRÁFICA DE CONTROL (BOXPLOT)
# =============================================================================

# Guardamos los límites a 3 desviaciones para usarlos en la gráfica
LCS_3 = media + (3 * desviacion_std)
LCI_3 = media - (3 * desviacion_std)

plt.figure(figsize=(8, 8))

# Creamos el Boxplot. 
# Por naturaleza, el boxplot dibuja la "caja" conformada por el cuartil 1 y el cuartil 3 automáticamente.
plt.boxplot(df['Monthly Wage'], vert=True, patch_artist=True, boxprops=dict(facecolor='lightblue'))

# Agregamos la Media (línea verde)
plt.axhline(media, color='green', linestyle='-', linewidth=2, label=f'Media: ${media:,.2f}')

# Agregamos los Límites de Control a 3 desviaciones estándar (líneas rojas punteadas)
plt.axhline(LCS_3, color='red', linestyle='--', linewidth=2, label=f'LCS (+3 Std): ${LCS_3:,.2f}')
plt.axhline(LCI_3, color='red', linestyle='--', linewidth=2, label=f'LCI (-3 Std): ${LCI_3:,.2f}')

plt.title('Boxplot / Gráfica de Control de Salarios')
plt.ylabel('Salario Mensual ($)')
plt.legend(loc='upper left') # Ponemos un cuadro explicativo de las líneas
plt.grid(axis='y', alpha=0.5)

# Mostramos el gráfico final
plt.show()