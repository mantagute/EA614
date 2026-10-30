import numpy as np
import matplotlib.pyplot as plt


def chebyshev_filter(array_w, cutoff_frequency, order, gain):
    Tn = calcula_coeficientes(array_w, cutoff_frequency, order)
    Habs = 1 / np.sqrt(1 + (gain ** 2) * (Tn ** 2))

    return Habs


def calcula_coeficientes(w,wc,n):
    
    Tn = np.zeros((w.size,))
    #determina os valores dos coeficientes segundo as expressões padronizadas
    Tn[abs(w) < wc] = np.cos(n*np.arccos(w[abs(w) < wc] / wc))
    Tn[abs(w) >= wc] = np.cosh(n*np.arccosh(w[abs(w) >= wc] / wc))
    return Tn

def butterworth_filter(cutoff_frequency, order, array_w):
    Habs =  1 / np.sqrt(1 + (array_w/cutoff_frequency) ** (2*order))

    return Habs


def FPB_ideal(cutoff_frequency, array_w):
    Habs = np.zeros(len(array_w))
    
    for i in range(len(array_w)):
        if np.abs(array_w[i]) <= cutoff_frequency:
            Habs[i] = 1.0
        else:
            Habs[i] = 0.0
            
    return Habs


cutoff_frequency = 10
gain = 0.2

array_w = np.linspace(0, 30, 3000) # frequencias maior que zero e maior que a Wc

for order in range (1,6): 
    Habs = chebyshev_filter(array_w, cutoff_frequency, order, gain)
    plt.plot(array_w, Habs, label=f'n = {order}')

plt.title('Resposta em Frequência - Filtro de Chebyshev')
plt.xlabel('Frequência $\\omega$ (rad/s)')
plt.ylabel('$|H_c(j\\omega)|$')
plt.axvline(cutoff_frequency, color='black', linestyle='--', alpha=0.5, label=r'$\omega_c$')
plt.grid(True)
plt.legend()
plt.show()

"""
Dá pra ver no gráfico que, quanto maior a ordem $n$, mais rápido é o decaimento do módulo da resposta em frequência depois que passa a frequência de corte. A ordem $n = 3$ acaba sendo um ponto doce bem nítido: enquanto $n = 1$ e $n = 2$ caem muito devagar, em $n = 3$ a queda acelera de verdade, entregando um corte bem mais seco sem precisar exagerar na ordem. Além disso, ao atingir a frequência de corte ($\omega_c = 10\text{ rad/s}$), todas as curvas se cruzam rigorosamente no mesmo ganho (em torno de $0{,}98$) e, a partir dali, todas experienciam decaimento, cada uma na sua velocidade, tendendo invariavelmente a 0. O único detalhe antes do corte (entre $0$ e $10\text{ rad/s}$) é que as ordens maiores trazem mais oscilações, mas todas ficam presas entre $0{,}98$ e $1{,}0$.
"""

gains = [0.1, 0.3, 0.5, 0.7, 0.9]
order = 3

for gain in gains:
    Habs = chebyshev_filter(array_w, cutoff_frequency, order, gain)
    plt.plot(array_w, Habs, label=f'e = {gain}')

plt.title('Resposta em Frequência - Filtro de Chebyshev')
plt.xlabel('Frequência $\\omega$ (rad/s)')
plt.ylabel('$|H_c(j\\omega)|$')
plt.axvline(cutoff_frequency, color='black', linestyle='--', alpha=0.5, label=r'$\omega_c$')
plt.grid(True)
plt.legend()
plt.show()

"""
Fixando a ordem em n=3, percebe-se que, antes da frequência de corte (ω<10 rad/s), quanto maior o valor de ϵ, maior é a oscilação do módulo da resposta em frequência, fazendo o ganho cair de forma bem mais profunda dentro da banda de passagem. Por outro lado, para frequências acima de ω , esse aumento de ϵ torna o decaimento bem mais rápido e expressivo na rejeição. Com isso, o valor ϵ=0,5 surge como uma escolha ótima de compromisso, entregando um decaimento intermediário consistente sem deformar excessivamente a banda de passagem com oscilações muito agressivas. Além disso, diferentemente do item (a), aqui as curvas não se cruzam no corte: quanto maior o ϵ, menor é o ganho atingido exatamente em ω =10 rad/s.
"""

for order in range (1,6): 
    Habs = butterworth_filter(cutoff_frequency, order, array_w)
    plt.plot(array_w, Habs, label=f'n = {order}')

plt.title('Resposta em Frequência - Filtro de Butterworth')
plt.xlabel('Frequência $\\omega$ (rad/s)')
plt.ylabel('$|H_B(j\\omega)|$')
plt.axvline(cutoff_frequency, color='black', linestyle='--', alpha=0.5, label=r'$\omega_c$')
plt.grid(True)
plt.legend()
plt.show()

"""
Dá pra perceber de novo que, para ordens maiores, o decaimento em direção a zero é bem mais acelerado na rejeição. Na banda de passagem, quanto maior o n, mais alta se mantém a magnitude (ficando mais grudada em 1,0) e mais abrupta é a queda perto do corte. Já para ordens menores que 3, a resposta decai de forma muito suave e gradativa, perdendo amplitude muito cedo. Isso consolida mais uma vez o n=3 como um ponto doce bem evidente, já que entrega uma queda rápida sem precisar subir tanto a ordem do circuito. Além disso, todas as curvas passam juntas no mesmo ponto em ω 
c
​	
 =10 rad/s, cravadas no ganho de aproximadamente 0,707.
"""

average_frequency = 7.5
tau = 2 * np.pi/average_frequency
array_w = np.linspace(0, 40, 3000)

X_jw = tau * np.sinc(array_w/average_frequency)

X_abs = np.abs(X_jw)

plt.figure(figsize=(10, 5))
plt.plot(array_w, X_abs, label=r'$|X(j\omega)|$', color='blue')
plt.title(r'Módulo da Transformada de Fourier $|X(j\omega)|$')
plt.xlabel('Frequência $\\omega$ (rad/s)')
plt.ylabel(r'$|X(j\omega)|$')
plt.grid(True)
plt.legend()
plt.show()

""""
Pelo gráfico, vê-se claramente que o módulo da transformada bate em zero de forma periódica sempre que a frequência é um múltiplo inteiro de 7,5 rad/s (ou seja, em 7,5, 15, 22,5, 30 e 37,5 rad/s). Isto acontece porque a fórmula analítica tem um termo em seno que zera exatamente nestes pontos. Depois da primeira descida forte até aos 7,5 rad/s, o sinal volta a subir e a descer em ondas sucessivas, mas o pico de cada subida seguinte fica progressivamente mais baixo, já que a frequência ω divide a expressão e vai esmagando a amplitude à medida que nos afastamos do zero
"""


habs_FPB = FPB_ideal(10,array_w)
habs_chebyshev = chebyshev_filter(array_w,10,4, 0.6)
habs_butterworth = butterworth_filter(10, 2, array_w)


Y_ideal = X_abs * habs_FPB
Y_chebyshev = X_abs * habs_chebyshev
Y_butterworth = X_abs * habs_butterworth

plt.figure(figsize=(10, 5))
plt.plot(array_w, habs_FPB, label='FPB Ideal', color='black', linestyle='--')
plt.plot(array_w, habs_chebyshev, label='Chebyshev (n=4, e=0.6)', color='red')
plt.plot(array_w, habs_butterworth, label='Butterworth (n=2)', color='blue')
plt.title('Comparação dos Filtros Passa-Baixas')
plt.xlabel('Frequência $\\omega$ (rad/s)')
plt.ylabel('$|H(j\\omega)|$')
plt.axvline(10, color='gray', linestyle=':', alpha=0.7, label=r'$\omega_c = 10$')
plt.grid(True)
plt.legend()
plt.show()

plt.figure(figsize=(10, 5))
plt.plot(array_w, Y_ideal, label='Saída FPB Ideal', color='black', linestyle='--')
plt.plot(array_w, Y_chebyshev, label='Saída Chebyshev', color='red')
plt.plot(array_w, Y_butterworth, label='Saída Butterworth', color='blue')
plt.title('Espectro das Saídas Filtradas $|Y(j\\omega)|$')
plt.xlabel('Frequência $\\omega$ (rad/s)')
plt.ylabel('$|Y(j\\omega)|$')
plt.axvline(10, color='gray', linestyle=':', alpha=0.7, label=r'$\omega_c = 10$')
plt.grid(True)
plt.legend()
plt.show()

"""
No primeiro gráfico, o FPB ideal apresenta o corte vertical esperado, mantendo ganho unitário até a frequência de corte de 10 rad/s e anulando-se logo em seguida. O filtro de Butterworth (n=2) tem uma descida contínua e suave, mas demora para atingir valores próximos de zero, mantendo caudas extensas na banda de rejeição. O filtro de Chebyshev (n=4,ϵ=0,6), por outro lado, oscila na banda de passagem — começando com um valor inicial mais baixo em torno de ω=0 —, contudo decai com bastante rapidez após os 10 rad/s.   
JPG
+ 4
No espectro de saída, essas características aparecem com clareza: até os 7,5 rad/s, as saídas do filtro ideal e do Butterworth praticamente coincidem, preservando a descida do sinal original, enquanto o Chebyshev atenua ligeiramente as frequências mais baixas devido às suas oscilações. Entre 7,5 e 10 rad/s, as três saídas ainda acompanham a subida da onda subsequente. Contudo, após a frequência de corte, o filtro ideal anula completamente a energia e o Chebyshev corta quase todo o sinal logo após os 15 rad/s. Já o Butterworth, por ser de ordem 2 e ter um decaimento lento, não barra a rejeição a tempo e deixa vazar energia suficiente para que os pulinhos seguintes da transformada do pulso continuem visíveis na saída.
"""