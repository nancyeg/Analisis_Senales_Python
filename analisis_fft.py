# AnalisisEspectral.py

import numpy as np
import matplotlib.pyplot as plt

# -----------------------------------------------------------
# 1. REPRESENTACIÓN DE SEÑALES EN EL DOMINIO DEL TIEMPO
# -----------------------------------------------------------

# --- 1.1. Definición de Parámetros de Muestreo ---
# Fs (Frecuencia de Muestreo): Debe ser al menos el doble de la frecuencia más alta (Teorema de Nyquist)
Fs = 1000        # Muestreamos a 1000 Hz
T = 1.0 / Fs     # Periodo de muestreo (tiempo entre muestras)
L = 1500         # Número total de muestras (longitud de la señal)
t = np.arange(0, L) * T # Vector de tiempo (de 0 a 1.5 segundos)

# --- 1.2. Creación de la Señal (Dos Tonos + Ruido) ---
f1 = 50          # Frecuencia del primer tono (50 Hz)
f2 = 120         # Frecuencia del segundo tono (120 Hz)
A1 = 0.7         # Amplitud del tono 1
A2 = 1.0         # Amplitud del tono 2

# Señal S: suma de dos senoides
S = A1 * np.sin(2 * np.pi * f1 * t) + \
    A2 * np.sin(2 * np.pi * f2 * t)

# Añadir Ruido: para simular una señal real y demostrar la utilidad de la FFT
noise = 2 * np.random.randn(L)
S_ruido = S + noise

# --- 1.3. Visualización en el Tiempo ---
plt.figure(figsize=(12, 4))
plt.plot(t, S_ruido)
plt.title('Señal Compuesta con Ruido (Dominio del Tiempo)')
plt.xlabel('Tiempo (s)')
plt.ylabel('Amplitud')
plt.grid(True, linestyle='--', alpha=0.6)
plt.xlim(0, 0.1) # Hacemos un zoom para ver que la señal está distorsionada por el ruido
plt.show()