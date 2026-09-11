# EA614 — Atividade Computacional 1: Cancelamento de Eco

João Gabriel Iuzviak Mantagute - 285570

Implementação da Atividade Computacional 1 da disciplina EA614 (Análise de Sinais), sobre sistemas LIT, convolução e cancelamento de eco.

## Escopo

A atividade está dividida em:

- **Parte Teórica** (itens a e b): dedução da resposta ao impulso do canal `h[n]` e da resposta combinada ideal canal-filtro.
- **Parte Computacional** (itens c, d e e): simulação do canal com eco, projeto de dois filtros candidatos ao cancelamento (`w1[n]` ajustado e `w2[n]` aleatório) e avaliação de suas saídas (`y1[n]` e `y2[n]`).

## Estrutura do repositório

```
EA614/
├── echoCancel.ipynb     # Notebook com a implementação e discussões dos itens c e d
├── nota_piano.wav       # Áudio fonte s[n] usado nas simulações
├── requirements.txt     # Dependências do ambiente Python
└── README.md
```

## Onde encontrar cada discussão

- **Itens (c) e (d)**: código, gráficos e discussões estão no notebook `echoCancel.ipynb`.
- **Demais itens**: as respostas e discussões encontram-se no relatório em PDF enviado via Classroom.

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

Se estiver usando o VS Code, abra `echoCancel.ipynb`, clique em **Select Kernel** (canto superior direito) e escolha o interpretador Python de dentro de `venv/` (algo como `venv/bin/python`). Isso garante que o notebook rode usando as dependências instaladas no ambiente virtual, e não uma instalação global do Python.

### 5. Desativar o ambiente (ao terminar)

```bash
deactivate
```    