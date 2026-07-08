import numpy as np
import matplotlib.pyplot as plt
import time

# 1. Definimos el número de puntos
N = 1024

# 2. Definimos el intervalo
# Usamos [0, 2pi] porque sin(x) completa un ciclo en este intervalo
x = np.linspace(0, 2*np.pi, N, endpoint=False)

# 3. Definimos la función
y = np.sin(x)

# 4. Aplicamos la FFT y medimos el tiempo de ejecución
tiempo_inicial = time.time()
Y = np.fft.fft(y)
tiempo_final = time.time()

tiempo_fft = tiempo_final - tiempo_inicial

# 5. Calculamos las frecuencias asociadas
dx = x[1] - x[0]
frecuencias = np.fft.fftfreq(N, d=dx)

# 6. Calculamos la magnitud del espectro
magnitud = np.abs(Y) / N

# 7. Tomamos solo las frecuencias positivas
mitad = N // 2
frecuencias_positivas = frecuencias[:mitad]
magnitud_positiva = magnitud[:mitad]

# 8. Imprimimos resultados importantes
print("Método FFT aplicado a f(x) = sin(x)")
print("Número de puntos:", N)
print("Tiempo de ejecución FFT:", tiempo_fft, "segundos")

indice_max = np.argmax(magnitud_positiva)
print("Frecuencia dominante:", frecuencias_positivas[indice_max])
print("Magnitud dominante:", magnitud_positiva[indice_max])

# 9. Gráfica de la función original
plt.figure()
plt.plot(x, y)
plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Función original: f(x) = sin(x)")
plt.grid()
plt.show()

# 10. Gráfica del espectro de frecuencias
plt.figure()
plt.stem(frecuencias_positivas, magnitud_positiva)
plt.xlabel("Frecuencia")
plt.ylabel("Magnitud")
plt.title("Espectro de frecuencias usando FFT")
plt.grid()
plt.show()