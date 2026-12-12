# Simulador de Autômato com Pilha Não Determinístico (APND)

Simulador em Python capaz de executar a computação de um **Autômato com Pilha Não Determinístico (APND)**, formalmente definido pela 6-upla $M = (\Sigma, Q, \delta, q_0, F, V)$, sobre palavras de entrada arbitrárias.

O programa utiliza **Busca em Largura (BFS)** para explorar computações paralelas geradas pelo não determinismo, suporta transições espontâneas ($\varepsilon$), operações de empilhamento de cadeias e exibe o rastro completo das configurações instantâneas tanto para palavras **aceitas** quanto **rejeitadas**.

---

## 📋 Funcionalidades

* **Leitura de autômatos via arquivo de texto:** Carrega estados, alfabetos de entrada e pilha, estado inicial, estados finais e regras de transição.
* **Suporte completo ao não determinismo:** Explora múltiplas transições aplicáveis simultaneamente sem interferência entre pilhas de diferentes ramificações.
* **Transições espontâneas e símbolos especiais:**
  * `eps`: Representa a cadeia vazia ($\varepsilon$) na entrada, no topo da pilha ou na cadeia empilhada.
  * `?`: Representa o teste de fim da palavra de entrada ou teste de pilha vazia.
* **Aceitação por estado final:** Aceita a palavra se existir pelo menos uma computação que consuma toda a entrada e alcance um estado $q \in F$, independentemente do conteúdo remanescente na pilha.
* **Rastreabilidade completa:**
  * **Modo detalhado (`--detalhado` ou `-d`):** Exibe todas as configurações instantâneas processadas durante a exploração.
  * **Caminho de aceitação e rejeição:** Apresenta a sequência passo a passo desde $q_0$ até o estado final (quando `ACEITA`) ou até o ponto de maior avanço antes do bloqueio (quando `REJEITA`).
* **Controle de ciclos infinitos:** Interrompe a execução ao atingir um limite $X$ de configurações processadas (`LIMITE ATINGIDO`), permitindo ao usuário estender a busca por mais $X$ passos.
* **Dois modos de execução:** Linha de comando direta ou modo interativo contínuo para testar várias palavras sobre um mesmo autômato.

---

## ⚙️ Pré-requisitos e Instalação

* **Python 3.6+** instalado na máquina (utiliza apenas bibliotecas padrão: `sys`, `os` e `collections`).
* Nenhuma dependência externa precisa ser instalada.

### Estrutura de Arquivos Recomendada

```text
simulador_apd/
├── simulador.py              # Código principal do simulador
├── simulador.bat             # Atalho opcional para execução direta no Windows (cmd)
├── criar_testes.py           # Script auxiliar para gerar os arquivos de teste
├── teste1_anbn.txt           # Autômato para L = {a^n b^n | n >= 0}
├── teste2_palindromos.txt    # Autômato não determinístico para palíndromos pares
├── teste3_cadeia_pilha.txt   # Autômato para L = {a^n b^{2n} | n >= 1}
├── teste4_limite_ciclo.txt   # Autômato com ciclo espontâneo para teste de limite X
└── README.md                 # Documentação do projeto
```

---

## 🚀 Como Executar

Abra o terminal (`cmd` ou PowerShell no Windows, ou Terminal no Linux/macOS) na pasta do projeto.

### 1. Modo Interativo (Recomendado para múltiplos testes)

Execute o simulador sem argumentos para carregar um arquivo de autômato uma única vez e testar várias palavras em sequência:

```bat
py simulador.py
```

O programa solicitará:
1. O nome do arquivo do autômato (ex: `teste1_anbn.txt`);
2. A palavra a ser testada (use `eps` para representar a palavra vazia);
3. Se deseja ativar o modo detalhado (`s` ou `n`).

### 2. Modo Direto via Linha de Comando

Passe o arquivo do autômato e a palavra diretamente como argumentos:

```bat
py simulador.py <arquivo_automato> <palavra> [--detalhado]
```

**Exemplos:**

```bat
:: Testar palavra aceita com visualização detalhada
py simulador.py teste1_anbn.txt aabb --detalhado

:: Testar palavra vazia
py simulador.py teste1_anbn.txt eps

:: Testar palavra rejeitada
py simulador.py teste1_anbn.txt aab
```

> **Dica para Windows:** Caso tenha criado o arquivo `simulador.bat` contendo `py "%~dp0simulador.py" %*`, você pode omitir o `py` e o `.py`:
> ```bat
> simulador teste1_anbn.txt aabb --detalhado
> ```

---

## 📄 Formato do Arquivo de Entrada

A descrição do autômato deve seguir rigorosamente a estrutura abaixo:

1. **Linha 1:** Quatro inteiros indicando: `<qtd_estados> <qtd_alf_entrada> <qtd_alf_pilha> <qtd_transicoes>`
2. **Linha 2:** Identificadores dos estados separados por espaço.
3. **Linha 3:** Símbolos do alfabeto de entrada (caracteres individuais).
4. **Linha 4:** Símbolos do alfabeto da pilha (caracteres individuais).
5. **Linha 5:** Identificador do estado inicial.
6. **Linha 6:** Quantidade de estados finais seguida por seus respectivos identificadores.
7. **Linhas seguintes:** Regras de transição (uma por linha) no formato de 5 campos:
   ```text
   estado_origem símbolo_lido topo_pilha estado_destino cadeia_empilhada
   ```

### Exemplo (`teste1_anbn.txt` — $L = \{a^n b^n \mid n \ge 0\}$)

```text
3 2 1 5
q0 q1 qf
a b
B
q0
1 qf
q0 a eps q0 B
q0 b B q1 eps
q0 ? ? qf eps
q1 b B q1 eps
q1 ? ? qf eps
```

* **Convenção de empilhamento:** Nas cadeias empilhadas (ex: `BB` ou `AB`), o símbolo **mais à esquerda** representa o novo topo da pilha.

---

## 🧪 Suíte de Testes Inclusa

Para gerar automaticamente os quatro arquivos de teste na pasta do projeto, execute:

```bat
py criar_testes.py
```

| Arquivo | Linguagem / Objetivo | Palavras Aceitas | Palavras Rejeitadas / Limite |
| :--- | :--- | :--- | :--- |
| `teste1_anbn.txt` | $L = \{a^n b^n \mid n \ge 0\}$ (palavra vazia e balanceamento) | `eps`, `ab`, `aabb` | `aab`, `abb`, `ba` |
| `teste2_palindromos.txt` | $L = \{ww^R \mid w \in \{a,b\}^*\}$ (não determinismo e transições $\varepsilon$) | `eps`, `aa`, `abba`, `baab` | `aba`, `abab`, `aabb` |
| `teste3_cadeia_pilha.txt` | $L = \{a^n b^{2n} \mid n \ge 1\}$ (empilhamento de cadeia `BB`) | `abb`, `aabbbb` | `eps`, `ab`, `aabbb` |
| `teste4_limite_ciclo.txt` | Ciclo espontâneo infinito (`q0 eps eps q0 X`) | `a` (aceita com pilha não vazia) | `eps`, `b` (`LIMITE ATINGIDO`) |
