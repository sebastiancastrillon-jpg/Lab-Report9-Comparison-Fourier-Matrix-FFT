import numpy as np
import matplotlib.pyplot as plt
import time

# ==========================================================
# 1. Definimos el número de puntos
# ==========================================================

N = 1024

# ==========================================================
# 2. Definimos el intervalo
# ==========================================================

# Usamos [0,2π) porque sin(x) completa un ciclo en este intervalo

x = np.linspace(0, 2*np.pi, N, endpoint=False)

dx = x[1] - x[0]

frecuencias = np.fft.fftfreq(N, d=dx)

mitad = N // 2
frecuencias_positivas = frecuencias[:mitad]

# ==========================================================
# PARTE 1
# FFT de una función seno
# ==========================================================

y = np.sin(x)

tiempo_inicial = time.time()
Y = np.fft.fft(y)
tiempo_final = time.time()

tiempo_fft = tiempo_final - tiempo_inicial

magnitud = np.abs(Y) / N
magnitud_positiva = magnitud[:mitad]

print("====================================")
print("FFT aplicada a f(x)=sin(x)")
print("====================================")
print("Número de puntos:", N)
print("Tiempo de ejecución:", tiempo_fft, "segundos")

indice_max = np.argmax(magnitud_positiva)

print("Frecuencia dominante:", frecuencias_positivas[indice_max])
print("Magnitud dominante:", magnitud_positiva[indice_max])

# ----------------------------------------------------------
# Figura 1
# ----------------------------------------------------------

plt.figure(figsize=(8,4))
plt.plot(x, y)
plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Función original: sin(x)")
plt.grid()
plt.show()

# ----------------------------------------------------------
# Figura 2
# ----------------------------------------------------------

plt.figure(figsize=(8,4))
plt.stem(frecuencias_positivas, magnitud_positiva)
plt.xlabel("Frecuencia")
plt.ylabel("Magnitud")
plt.title("Espectro de frecuencias de sin(x)")
plt.grid()
plt.show()

# ==========================================================
# PARTE 2
# FFT de una combinación de dos senos
# ==========================================================

y2 = np.sin(x) + 0.5*np.sin(5*x)

tiempo_inicial = time.time()
Y2 = np.fft.fft(y2)
tiempo_final = time.time()

tiempo_fft2 = tiempo_final - tiempo_inicial

magnitud2 = np.abs(Y2) / N
magnitud2_positiva = magnitud2[:mitad]

print("\n====================================")
print("FFT aplicada a sin(x)+0.5sin(5x)")
print("====================================")
print("Tiempo de ejecución:", tiempo_fft2, "segundos")

# Buscamos las dos frecuencias principales

indices = np.argsort(magnitud2_positiva)[-2:]

print("Frecuencias dominantes:")

for i in indices[::-1]:
    print("Frecuencia:", frecuencias_positivas[i],
          " Magnitud:", magnitud2_positiva[i])

# ----------------------------------------------------------
# Figura 3
# ----------------------------------------------------------

plt.figure(figsize=(8,4))
plt.plot(x, y2)
plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Función: sin(x) + 0.5 sin(5x)")
plt.grid()
plt.show()

# ----------------------------------------------------------
# Figura 4
# ----------------------------------------------------------

plt.figure(figsize=(8,4))
plt.stem(frecuencias_positivas, magnitud2_positiva)
plt.xlabel("Frecuencia")
plt.ylabel("Magnitud")
plt.title("Espectro de frecuencias de la señal compuesta")
plt.grid()
plt.show()