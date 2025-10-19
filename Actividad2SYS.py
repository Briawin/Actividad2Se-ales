Python 3.13.9 (tags/v3.13.9:8183fa5, Oct 14 2025, 14:09:13) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
# 1. Importación de librerías
# ================================================
import numpy as np
import matplotlib.pyplot as plt

# ================================================
# 2. Definición de las señales en el dominio del tiempo
# ================================================

# Vector de tiempo
t = np.linspace(-5, 5, 1000)  # tiempo entre -5 y 5 segundos

... # Señal 1: Pulso rectangular
... # Se define con valores 1 entre -1 y 1, y 0 en otro caso
... rect = np.where(np.abs(t) <= 1, 1, 0)
... 
... # Señal 2: Función escalón (unit step)
... # Vale 0 para t<0 y 1 para t>=0
... u = np.where(t >= 0, 1, 0)
... 
... # Señal 3: Función senoidal
... # Frecuencia = 2 Hz
... f = 2
... seno = np.sin(2 * np.pi * f * t)
... 
... # ================================================
... # 3. Cálculo de la Transformada de Fourier usando np.fft.fft()
... # ================================================
... 
... def calcular_fft(signal, t):
...     N = len(t)
...     T = t[1] - t[0]  # periodo de muestreo
...     fft_signal = np.fft.fft(signal)
...     fft_shifted = np.fft.fftshift(fft_signal)  # centra el espectro
...     freqs = np.fft.fftfreq(N, T)
...     freqs_shifted = np.fft.fftshift(freqs)
...     return freqs_shifted, fft_shifted
... 
... # FFT de las tres señales
... freq_rect, FFT_rect = calcular_fft(rect, t)
... freq_u, FFT_u = calcular_fft(u, t)
... freq_seno, FFT_seno = calcular_fft(seno, t)
... 
... # ================================================
... # 4. Gráficas en el dominio del tiempo y frecuencia
... # ================================================
... 
... def graficar_senal_y_fft(t, señal, freq, FFT, titulo):
...     plt.figure(figsize=(12,5))
...     plt.subplot(1,2,1)
...     plt.plot(t, señal)
...     plt.title(f"Señal en el tiempo: {titulo}")
    plt.xlabel("Tiempo [s]")
    plt.ylabel("Amplitud")
    plt.grid(True)

    plt.subplot(1,2,2)
    plt.plot(freq, np.abs(FFT))
    plt.title(f"Magnitud del espectro de frecuencia: {titulo}")
    plt.xlabel("Frecuencia [Hz]")
    plt.ylabel("|X(f)|")
    plt.grid(True)
    plt.tight_layout()
    plt.show()

# Graficar cada señal
graficar_senal_y_fft(t, rect, freq_rect, FFT_rect, "Pulso Rectangular")
graficar_senal_y_fft(t, u, freq_u, FFT_u, "Función Escalón")
graficar_senal_y_fft(t, seno, freq_seno, FFT_seno, "Función Senoidal")

# ================================================
# 5. Análisis de Propiedades
# ================================================

# Propiedad 1: Linealidad
# FFT(a*x1 + b*x2) = a*FFT(x1) + b*FFT(x2)
a, b = 0.5, 0.5
comb = a*rect + b*seno
freq_comb, FFT_comb = calcular_fft(comb, t)
FFT_linealidad = a*FFT_rect + b*FFT_seno

plt.figure(figsize=(10,4))
plt.plot(freq_comb, np.abs(FFT_comb), label="FFT(a*x1 + b*x2)")
plt.plot(freq_comb, np.abs(FFT_linealidad), '--', label="a*FFT(x1) + b*FFT(x2)")
plt.title("Propiedad de Linealidad")
plt.xlabel("Frecuencia [Hz]")
plt.ylabel("|X(f)|")
plt.legend()
plt.grid(True)
plt.show()

# Propiedad 2: Desplazamiento en el tiempo
# x(t - t0) ↔ e^{-j2πf t0} X(f)
t0 = 1
rect_shifted = np.where(np.abs(t - t0) <= 1, 1, 0)
freq_shift, FFT_shift = calcular_fft(rect_shifted, t)

plt.figure(figsize=(10,4))
plt.plot(freq_rect, np.angle(FFT_rect), label="Fase original")
plt.plot(freq_shift, np.angle(FFT_shift), label="Fase desplazada")
plt.title("Propiedad de Desplazamiento en el Tiempo")
plt.xlabel("Frecuencia [Hz]")
plt.ylabel("Fase [rad]")
plt.legend()
plt.grid(True)
plt.show()

# Propiedad 3: Escalamiento en frecuencia
# x(a*t) ↔ (1/|a|) * X(f/a)
a = 2
rect_esc = np.where(np.abs(a*t) <= 1, 1, 0)
freq_esc, FFT_esc = calcular_fft(rect_esc, t)

plt.figure(figsize=(10,4))
plt.plot(freq_rect, np.abs(FFT_rect), label="Original")
plt.plot(freq_esc, np.abs(FFT_esc), label="Escalada (a=2)")
plt.title("Propiedad de Escalamiento en Frecuencia")
plt.xlabel("Frecuencia [Hz]")
plt.ylabel("|X(f)|")
plt.legend()
plt.grid(True)
