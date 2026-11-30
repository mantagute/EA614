# EA614 — Atividade Computacional 4: Amostragem e DFT

João Gabriel Iuzviak Mantagute - 285570

Implementação da Atividade Computacional 4 da disciplina EA614 (Análise de Sinais), sobre amostragem, o fenômeno de *aliasing* e sua mitigação via filtragem passa-baixas em sinais de áudio, além da análise espectral e identificação de frequências utilizando a Transformada Discreta de Fourier (DFT/FFT).

## Escopo

A atividade está dividida em duas partes:

- **Parte 1 — Amostragem e *Aliasing*** (itens a a e):
  - **Análise espectral e decimação** (itens a e b): carregamento de um trecho de 60 s da música *Money for Nothing* (Dire Straits) a `fs = 44,1 kHz`, análise do espectro de magnitude `|Y(e^{jΩ})|` relacionando frequências digitais (`Ω [rad]`) e analógicas (`f [Hz]`), e subamostragem por fator `M = 6` (`fs/M = 7350 Hz`) avaliando os efeitos visuais e auditivos do *aliasing*.
  - **Projeto de filtros passa-baixas via janela de Kaiser** (item c): análise comparativa da resposta em frequência `|H(e^{jΩ})|` para três especificações (`Ωp = 0,45 rad, Ωr = 2 rad`; `Ωp = 0,45 rad, Ωr = 0,5 rad`; e `Ωp = 1,5 rad, Ωr = 2 rad`) para escolha do filtro anti-*aliasing* adequado à decimação por `M = 6`.
  - **Filtragem anti-*aliasing* e subamostragem** (itens d e e): filtragem do sinal original com o FPB de Kaiser selecionado (`Ωp = 0,45 rad` e `Ωr = 0,5 rad`) seguida de decimação por `M = 6`, comparando os espectros e a qualidade sonora com o sinal subamostrado sem pré-filtragem.
- **Parte 2 — DFT e Identificação de Frequências** (item f): aplicação da FFT sobre um registro de eletroencefalografia (`EEG.csv`, `fs = 250 Hz`, `N = 1500` amostras) para visualização do espectro de magnitude no intervalo de `0` a `fs/2` (`125 Hz`) e identificação da frequência analógica `fe` do estímulo visual.

## Estrutura do diretório

```
lab4/
├── data/
│   ├── Dire_Straits_Money_For_Nothing.mp3   # Sinal de áudio utilizado na Parte 1
│   └── EEG.csv                              # Registro de EEG utilizado na Parte 2
├── Amostragem.ipynb                         # Notebook com a implementação, gráficos e áudios dos itens (a) a (f)
├── requirements.txt                         # Dependências do ambiente Python
└── README.md
```

## Onde encontrar cada discussão

- **Itens (a) a (f)**: a implementação, os gráficos e os players de áudio para comparação auditiva estão no notebook `Amostragem.ipynb`, com as análises detalhadas consolidadas no relatório da atividade.

## Ambiente

Recomenda-se rodar o projeto em um ambiente virtual, para isolar as dependências do restante do sistema.

### 1. Criar o ambiente virtual

Dentro da pasta `lab4/`:

```bash
python3 -m venv venv
```

Isso cria uma pasta `venv/` com uma instalação Python isolada (ela já está ignorada no `.gitignore`, então não sobe pro repositório).

### 2. Ativar o ambiente virtual

**macOS / Linux:**

```bash
source venv/bin/activate
```

**Windows (PowerShell):**

```powershell
venv\Scripts\Activate.ps1
```

Quando ativado, o terminal passa a mostrar `(venv)` no início da linha, indicando que os pacotes serão instalados/usados dentro desse ambiente isolado.

### 3. Instalar as dependências

Com o ambiente ativado:

```bash
pip install -r requirements.txt
```

### 4. Selecionar o kernel no notebook

Se estiver usando o VS Code, abra `Amostragem.ipynb`, clique em **Select Kernel** (canto superior direito) e escolha o interpretador Python de dentro de `venv/` (algo como `venv/bin/python`). Isso garante que o notebook rode usando as dependências instaladas no ambiente virtual, e não uma instalação global do Python.

Se preferir usar o Jupyter puro em vez do VS Code, registre o kernel do ambiente antes de abrir:

```bash
python -m ipykernel install --user --name=ea614-venv
jupyter notebook Amostragem.ipynb
```

e selecione o kernel `ea614-venv` dentro do notebook.

### 5. Desativar o ambiente (ao terminar)

```bash
deactivate
```
