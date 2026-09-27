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