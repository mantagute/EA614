# EA614 — Atividade Computacional 3: Filtros Passa-Baixas Práticos

João Gabriel Iuzviak Mantagute - 285570

Implementação da Atividade Computacional 3 da disciplina EA614 (Análise de Sinais), sobre o comportamento de filtros passa-baixas (FPBs) práticos e ideais no domínio da frequência e filtragem de um pulso retangular.

## Escopo

A atividade está dividida em:

- **Filtro de Chebyshev** (itens a e b): implementação da resposta em magnitude via polinômios de Chebyshev e análise do impacto da ordem `n` e do parâmetro de ondulação `ϵ` nas bandas de passagem, transição e rejeição.
- **Filtro de Butterworth** (item c): implementação da resposta em magnitude e análise do comportamento em função da ordem `n` do filtro.
- **Filtragem de um pulso retangular** (itens d e e): dedução analítica e gráfico do espectro `|X(jω)|` do pulso retangular, seguido da filtragem comparativa utilizando o FPB ideal, o filtro de Chebyshev (`n = 4`, `ϵ = 0,6`) e o filtro de Butterworth (`n = 2`), analisando os espectros de saída `|Y(jω)|`.

## Estrutura do repositório

```
EA614/
├── atividade3_ea614.ipynb   # Notebook com a implementação, gráficos e discussões dos itens (a) a (e)
├── requirements.txt         # Dependências do ambiente Python
└── README.md
```

## Onde encontrar cada discussão

- **Itens (a) a (e)**: código, deduções, gráficos e discussões estão todos integrados no notebook `atividade3_ea614.ipynb`.

## Ambiente

Recomenda-se rodar o projeto em um ambiente virtual, para isolar as dependências do restante do sistema.

### 1. Criar o ambiente virtual

Na raiz do repositório:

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

Se estiver usando o VS Code, abra `atividade3_ea614.ipynb`, clique em **Select Kernel** (canto superior direito) e escolha o interpretador Python de dentro de `venv/` (algo como `venv/bin/python`). Isso garante que o notebook rode usando as dependências instaladas no ambiente virtual, e não uma instalação global do Python.

Se preferir usar o Jupyter puro em vez do VS Code, registre o kernel do ambiente antes de abrir:

```bash
python -m ipykernel install --user --name=ea614-venv
jupyter notebook atividade3_ea614.ipynb
```

e selecione o kernel `ea614-venv` dentro do notebook.

### 5. Desativar o ambiente (ao terminar)

```bash
deactivate
```