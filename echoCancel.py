import numpy as np

def Convolute(a, b):
    return np.convolve(a, b)


def main():

    timeDelay = 24000
    zerosBlock = [0] * (timeDelay - 1)

    impulseResponseTarget1 = [1] + zerosBlock + [0.31] + zerosBlock + [0.31 ** 2]

    impulseResponseTarget2 = np.random.rand(2*timeDelay,)

    impulseResponseRaw = [1] + zerosBlock + [-0.31]

    combinedImpulseResponse1 = Convolute(impulseResponseTarget1, impulseResponseRaw)
    combinedImpulseResponse2 = Convolute(impulseResponseTarget2, impulseResponseRaw)

    print("Combined Impulse Response 1:", combinedImpulseResponse1)
    print("Combined Impulse Response 2:", combinedImpulseResponse2)

    exit(0)

if __name__ == "__main__":
    main()

"""
    O cancelamento total do eco ocorre para a convolução entre a resposta ao impulso do alvo e a resposta ao impulso do sinal cru,
    resultando no impulso unitário. Nesse sentido, o primeiro filtro se aproxima mais dessa resposta combinada ideal e, portanto, 
    é mais eficaz no cancelamento do eco.
"""

