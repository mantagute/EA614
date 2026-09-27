import numpy as np
import matplotlib.pyplot as plt

PERIOD = 7
FUNDAMENTAL_FREQUENCY = 2 * np.pi / PERIOD

time_array = np.linspace(-PERIOD/2, PERIOD/2, 1000)

def signalX(time_array):
    
    result = np.zeros(len(time_array))
    
    for i in range(len(time_array)):
        val = time_array[i] 
        
        if (val > -2) and (val <= -1):
            result[i] = 1
        elif (val > -1) and (val <= 0):
            result[i] = -2 * val
        elif (val > 0) and (val <= 1):
            result[i] = 2 * val
        elif (val > 1) and (val <= 2):
            result[i] = 1
        else:
            result[i] = 0
            
    return result

def coefficient_ak(k):
    if (k == 0):
        return 4/7
    return (1/(k*np.pi)) * ( ( (7/(k*np.pi)) * (np.cos((2*k*np.pi)/7) - 1) ) + np.sin((4*k*np.pi)/7) + np.sin((2*k*np.pi)/7))

def approximatedFourierSerieForSignalX(N):
    result = 0
    for k in range(-N, N + 1):
        result = result + coefficient_ak(k) * np.exp(1j * k * FUNDAMENTAL_FREQUENCY * time_array)

    return np.real(result)  


N = [1, 10, 20, 50]

for n in N:
    plt.figure()
    plt.plot(time_array, signalX(time_array), label='Signal X', color="blue")
    plt.plot(time_array, approximatedFourierSerieForSignalX(n), label="Fourier Series Approximation (N={})".format(n), color="red")
    plt.title("Fourier Series Approximation of Signal X (N={})".format(n))
    plt.xlabel("Time")
    plt.ylabel("Amplitude")
    plt.legend()
    plt.grid(True)
    plt.show()

def mediumErrorPower(signalX, approximatedSignalx):
    error = signalX - approximatedSignalx
    power = np.mean(error**2)
    return power

for n in N: 
    print("Mean Error Power for N={}: {}".format(n, mediumErrorPower(signalX(time_array), approximatedFourierSerieForSignalX(n))))


frequencies = []
ak_modules = []

for k in range (-50, 50 + 1):
    frequencies.append(k * FUNDAMENTAL_FREQUENCY)
    ak_modules.append(np.abs(coefficient_ak(k)))

plt.figure()
plt.stem(frequencies, ak_modules)
plt.title("Magnitude of Fourier Coefficients |ak|")
plt.xlabel("w (rad/s)")
plt.ylabel("|ak|")
plt.grid(True)
plt.show()

""""
    É notória a simetra de |ak| com |a-k| em relacao ao eixo vertical, manifestando a simetria par de x(t). Ou seja x(t) = x(-t). Alem disso,
    é válido destacar que isso ja era um comportamento esperado, uma vez que x(t) é um sinal real. temos coeficientes com simterias conjugadas em
    que o efeito do sinal trocado desaparece, tendo amplitudes identicas para harmonicos de mesmo k.
"""

CAPACITANCE = (10**-6)
RESISTIVITY = (10**5)


CUTOFF_FREQUENCY = 1/ (CAPACITANCE * RESISTIVITY)

w = np.logspace(-3, 3, 500)

FREQUENCY_RESPONSE = 1/ (1 - 1j*CUTOFF_FREQUENCY/w)

# Extração de Módulo e Fase (comandos exigidos pelo enunciado)
H_module = np.abs(FREQUENCY_RESPONSE)
H_phase = np.angle(FREQUENCY_RESPONSE) 

# 4. Plotagem (Módulo)
plt.figure(figsize=(10, 4))
plt.semilogx(w, H_module, color='blue')
plt.title("Resposta em Frequência do Circuito RC - Módulo |H(jw)|")
plt.xlabel("Frequência w (rad/s)")
plt.ylabel("Magnitude")
plt.grid(True, which="both", ls="-") 
plt.show()

# 5. Plotagem (Fase)
plt.figure(figsize=(10, 4))
plt.semilogx(w, H_phase, color='orange')
plt.title("Resposta em Frequência do Circuito RC - Fase")
plt.xlabel("Frequência w (rad/s)")
plt.ylabel("Fase (radianos)")
plt.grid(True, which="both", ls="-")
plt.show()
