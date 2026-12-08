# Processamento Digital de Sinais & Análise Espectral (EA614)

Portfólio prático de engenharia focado em **Processamento Digital de Sinais (DSP)**, **Projeto de Filtros** e **Análise Espectral** implementado em Python (`NumPy`, `Matplotlib`, `Librosa`, `Jupyter`), consolidando as atividades computacionais da disciplina **EA614 — Análise de Sinais**.


---

## Visão Geral & Relevância de Mercado

Este repositório reúne quatro laboratórios computacionais que conectam fundamentos matemáticos de sinais e sistemas a problemas reais de engenharia e ciência de dados. Em vez de depender exclusivamente de funções prontas de alto nível, grande parte dos algoritmos — como coeficientes de Chebyshev, filtros de Butterworth, janelas de Kaiser e aproximações harmônicas — foi implementada diretamente a partir de suas equações fundamentais e validada de forma visual, numérica e auditiva.

As técnicas aplicadas neste projeto traduzem-se diretamente para áreas-chave da indústria:

- **Áudio & Telecomunicações:** modelagem de canais com eco, equalização e cancelamento via convolução discreta, e conversão de taxa de amostragem (*downsampling*) com mitigação de *aliasing*.
- **Engenharia Biomédica & Neurotecnologia:** análise espectral via DFT/FFT para detecção de frequências dominantes e estímulos em registros reais de eletroencefalografia (EEG).
- **Eletrônica, Sistemas Embarcados & IoT:** caracterização em módulo e fase de circuitos físicos (RC) e avaliação de compromissos (*trade-offs*) entre seletividade, ordem e ondulação no projeto de filtros práticos (Chebyshev vs. Butterworth).
- **Ciência de Dados & Séries Temporais:** decomposição espectral, verificação cruzada entre soluções analíticas e numéricas e mensuração de convergência por potência média do erro (MSE).

---

## Competências Técnicas Demonstradas

- **Sistemas LIT & Convolução Discreta:** análise de resposta ao impulso, cascata canal-filtro e mitigação de eco em sinais de áudio.
- **Análise de Fourier (Série, Transformada e DFT/FFT):** síntese harmônica, análise de convergência energética, fenômeno de Gibbs, simetria espectral e estimação de frequências em séries temporais reais.
- **Projeto e Análise de Filtros:** caracterização de filtro analógico RC passa-altas, projeto de filtros passa-baixas práticos (Chebyshev Tipo I via polinômios $T_n$ e Butterworth) e projeto de filtros FIR do zero via janela de Kaiser (função de Bessel $I_0$).
- **Amostragem & Taxa de Amostragem:** aplicação prática do teorema de Nyquist-Shannon, decimação ($M = 6$) e filtragem *anti-aliasing* com validação espectral e auditiva.
- **Engenharia de Software Científica em Python:** implementação algorítmica limpa em `NumPy`, validação cruzada analítica vs. numérica (`np.trapezoid`), visualização técnica com `Matplotlib`, reprodução interativa de áudio (`Librosa` + `IPython.display`) e reprodutibilidade via `venv` e `requirements.txt`.

---

## Mapa dos Projetos (Resumo Executivo)

| Módulo | Problema / Caso de Uso | Técnicas & Algoritmos | Sinal / Dados | Principais Resultados |
| :--- | :--- | :--- | :--- | :--- |
| [**Lab 1**](./lab1/) | Cancelamento de eco em canal discreto | Sistemas LIT, Convolução Discreta, Filtro FIR compensador | Áudio `nota_piano.wav` (`16 kHz`) | Resposta combinada próxima de $\delta[n]$ e remoção perceptível do eco frente a baseline aleatório |
| [**Lab 2**](./lab2/) | Síntese harmônica, convergência e filtragem RC | Série de Fourier, Fenômeno de Gibbs, Validação Numérica, Autofunções/Autovalores | Sinal periódico par ($T = 7$) e Circuito RC | Redução de **~97,7%** na potência média do erro ($N=1 \to 50$) e caracterização passa-altas ($\omega_c = 10\text{ rad/s}$) |
| [**Lab 3**](./lab3/) | Projeto e *trade-offs* de filtros passa-baixas | Polinômios de Chebyshev ($T_n$), Butterworth, Transformada de Fourier | Pulso retangular ($\omega_m = 7{,}5\text{ rad/s}$) | Identificação de $n = 3$ e $\epsilon = 0{,}5$ como pontos de compromisso; comparação espectral pós-filtragem |
| [**Lab 4**](./lab4/) | Decimação com *anti-aliasing* e espectro de EEG | Decimação ($M = 6$), Filtro FIR via Janela de Kaiser ($I_0$), FFT/DFT | Áudio MP3 (`44,1 kHz`) e `EEG.csv` (`250 Hz`) | Eliminação de *aliasing* na redução para $7\,350\text{ Hz}$ e detecção de estímulo visual em **$11{,}67\text{ Hz}$** ($k = 70$) |

---

## Detalhamento Técnico dos Laboratórios

### Lab 1 — Cancelamento de Eco em Sinais de Áudio
> [`echoCancel.ipynb`](./lab1/echoCancel.ipynb) · [`lab1/README.md`](./lab1/README.md)

- **Desafio:** Modelar um canal acústico com eco e projetar um filtro discreto capaz de compensar a distorção temporal sem degradar o sinal original.
- **Abordagem Técnica:**
  - Modelagem do canal com eco pela resposta ao impulso $h[n] = \delta[n] - 0{,}31\,\delta[n - 24000]$ (atraso de $1{,}5\text{ s}$ em $f_s = 16\text{ kHz}$) aplicado ao sinal `nota_piano.wav`.
  - Projeto do filtro FIR compensador $w_1[n] = \delta[n] + 0{,}31\,\delta[n - 24000] + 0{,}31^2\,\delta[n - 48000]$ e comparação direta contra um filtro aleatório $w_2[n]$ usado como *baseline*.
  - Avaliação da resposta combinada canal-filtro ($g_1[n] = w_1[n] * h[n]$ vs. $g_2[n] = w_2[n] * h[n]$).
- **Resultados & Insights:**
  - $g_1[n]$ concentra energia próxima da origem em poucos coeficientes significativos, aproximando-se do impulso unitário ideal $\delta[n]$, enquanto $g_2[n]$ espalha energia ao longo de todo o sinal.
  - Validação visual no domínio do tempo e comparação auditiva A/B via players interativos no notebook, confirmando a recuperação da clareza de $s[n]$ em $y_1[n]$ frente ao ruído contínuo gerado por $y_2[n]$.

---

### Lab 2 — Série de Fourier, Convergência e Filtragem em Circuito RC
> [`atividade2_ea614.ipynb`](./lab2/atividade2_ea614.ipynb) · [`lab2/README.md`](./lab2/README.md)

- **Desafio:** Reconstruir um sinal periódico descontínuo via Série de Fourier, quantificar o erro de truncamento e simular sua passagem por um sistema LIT físico no domínio da frequência.
- **Abordagem Técnica:**
  - Dedução analítica dos coeficientes $a_k$ de um sinal periódico par ($T = 7$) com verificação numérica cruzada por integração trapezoidal (`np.trapezoid`).
  - Reconstrução truncada para $N \in \{1, 10, 20, 50\}$ harmônicas, cálculo da potência média do erro $P_N$ e inspeção da simetria par em $|a_k|$.
  - Caracterização em módulo e fase de um circuito RC passa-altas ($R = 100\text{ k}\Omega$, $C = 1\,\mu\text{F}$, $\omega_c = 10\text{ rad/s}$) e obtenção da saída para $N = 50$ pela propriedade de autofunções e autovalores ($a_k \cdot H(jk\omega_0)$).
- **Resultados & Insights:**
  - Redução de **~97,7%** na potência média do erro ao expandir de $N = 1$ (`0.169800`) para $N = 50$ (`0.003924`), demonstrando convergência energética mesmo com a persistência localizada do **fenômeno de Gibbs** nas descontinuidades.
  - Comparação crítica entre a saída truncada ($N = 50$) e a resposta exata, evidenciando a remoção da componente DC pelo filtro passa-altas, a transição de simetria par para ímpar na forma de onda e o impacto das oscilações de Gibbs nos picos transitórios.

---

### Lab 3 — Projeto e Comparação de Filtros Passa-Baixas Práticos
> [`atividade3_ea614.ipynb`](./lab3/atividade3_ea614.ipynb) · [`lab3/README.md`](./lab3/README.md)

- **Desafio:** Analisar os compromissos de projeto entre filtros passa-baixas práticos (Chebyshev e Butterworth) e comparar seu desempenho espectral frente a um FPB ideal na filtragem de um pulso retangular.
- **Abordagem Técnica:**
  - Implementação direta em `NumPy` do filtro de **Chebyshev** via polinômios $T_n(\omega/\omega_c)$, variando ordem $n \in [1, 5]$ e parâmetro de ondulação $\epsilon \in [0{,}1; 0{,}9]$, e do filtro de **Butterworth** para $n \in [1, 5]$ (ganho $-3\text{ dB} \approx 0{,}707$ em $\omega_c = 10\text{ rad/s}$).
  - Dedução analítica e plotagem do espectro $|X(j\omega)|$ de um pulso retangular ($\tau = 2\pi/\omega_m$, $\omega_m = 7{,}5\text{ rad/s}$), identificando os zeros periódicos da função $\text{sinc}$.
  - Filtragem comparativa do pulso utilizando FPB Ideal, Chebyshev ($n = 4$, $\epsilon = 0{,}6$) e Butterworth ($n = 2$).
- **Resultados & Insights:**
  - Identificação empírica de $n = 3$ como ponto de equilíbrio (*sweet spot*) entre seletividade de corte e complexidade, e de $\epsilon = 0{,}5$ no Chebyshev como compromisso entre *ripple* na banda de passagem e taxa de atenuação na rejeição.
  - Demonstração clara no espectro de saída $|Y(j\omega)|$: o Butterworth ($n = 2$) preserva melhor as baixas frequências, mas permite vazamento de lóbulos secundários pós-corte; o Chebyshev ($n = 4$, $\epsilon = 0{,}6$) introduz atenuação inicial pelo *ripple*, porém suprime rapidamente a energia após $15\text{ rad/s}$.

---

### Lab 4 — Amostragem, Filtragem Anti-Aliasing (Kaiser) e Análise Espectral de EEG
> [`Amostragem.ipynb`](./lab4/Amostragem.ipynb) · [`lab4/README.md`](./lab4/README.md)

- **Desafio:** Reduzir a taxa de amostragem de um sinal de áudio real sem introduzir distorção por *aliasing* e extrair a frequência dominante de um registro biomédico de EEG via FFT.
- **Abordagem Técnica:**
  - **Parte 1 (Áudio & Anti-Aliasing):** Carregamento de $60\text{ s}$ da faixa *Money For Nothing* (Dire Straits) em $f_s = 44\,100\text{ Hz}$ e decimação por fator $M = 6$ ($f_{s,\text{dec}} = 7\,350\text{ Hz}$). Implementação do zero de filtros FIR passa-baixas via **janela de Kaiser** (`np.i0` + `np.sinc`), avaliando três especificações $(\Omega_p, \Omega_r)$ frente ao limite de Nyquist ($\pi/6 \approx 0{,}52\text{ rad}$). Seleção da especificação $\Omega_p = 0{,}45\text{ rad}$ e $\Omega_r = 0{,}50\text{ rad}$ para pré-filtragem por convolução linear antes da decimação.
  - **Parte 2 (Biomédica / EEG):** Cálculo da DFT via `np.fft.fft` sobre registro occipital (`EEG.csv`, $f_s = 250\text{ Hz}$, $N = 1\,500$ amostras / $6\text{ s}$) no intervalo útil de $0$ a $f_s/2 = 125\text{ Hz}$.
- **Resultados & Insights:**
  - Validação espectral e comparação auditiva A/B comprovando a mitigação do *aliasing* no sinal pré-filtrado e decimado em relação à subamostragem direta sem filtro.
  - Identificação precisa do pico espectral associado ao estímulo visual no sinal de EEG em **$f_e = 11{,}67\text{ Hz}$** (índice $k = 70$).

---

## Estrutura do Repositório

```text
EA614/
├── README.md                                  # Visão geral e guia do portfólio
├── lab1/
│   ├── echoCancel.ipynb                       # Cancelamento de eco via convolução discreta
│   ├── nota_piano.wav                         # Áudio de referência (s[n])
│   ├── requirements.txt                       # Dependências do Lab 1
│   └── README.md                              # Documentação específica do Lab 1
├── lab2/
│   ├── atividade2_ea614.ipynb                 # Série de Fourier, Gibbs e resposta de filtro RC
│   ├── requirements.txt                       # Dependências do Lab 2
│   └── README.md                              # Documentação específica do Lab 2
├── lab3/
│   ├── atividade3_ea614.ipynb                 # Filtros Chebyshev, Butterworth e filtragem de pulso
│   ├── requirements.txt                       # Dependências do Lab 3
│   └── README.md                              # Documentação específica do Lab 3
└── lab4/
    ├── Amostragem.ipynb                       # Decimação, filtro de Kaiser e FFT em EEG
    ├── data/
    │   ├── Dire_Straits_Money_For_Nothing.mp3 # Áudio utilizado na análise de amostragem
    │   └── EEG.csv                            # Série temporal occipital de EEG (fs = 250 Hz)
    ├── requirements.txt                       # Dependências do Lab 4
    └── README.md                              # Documentação específica do Lab 4
```

---

## Stack Tecnológica & Como Executar

Cada laboratório possui seu próprio arquivo `requirements.txt` para garantir isolamento e reprodutibilidade. As principais bibliotecas utilizadas são `NumPy`, `Matplotlib`, `Librosa`, `SoundFile` e `Jupyter / IPython`.

### 1. Clonar o repositório

```bash
git clone https://github.com/mantagute/EA614.git
cd EA614
```

### 2. Criar e ativar o ambiente virtual no laboratório desejado

Substitua `lab4` pelo diretório do módulo que deseja executar (`lab1`, `lab2`, `lab3` ou `lab4`):

```bash
cd lab4
python3 -m venv venv
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

**Windows (PowerShell):**

```powershell
venv\Scripts\Activate.ps1
```

### 3. Instalar dependências e abrir o notebook

```bash
pip install -r requirements.txt
jupyter notebook
```

Alternativamente, abra o arquivo `.ipynb` diretamente no **VS Code**, clique em **Select Kernel** e aponte para o interpretador Python dentro de `venv/`.

---

## Autor & Contato

**João Gabriel Iuzviak Mantagute**

- **GitHub:** [github.com/mantagute](https://github.com/mantagute)
- **E-mail:** [joaogabrieliuzviakmantagute@gmail.com](mailto:joaogabrieliuzviakmantagute@gmail.com)
