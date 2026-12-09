# 🎮 Jogo da Velha com Inteligência Artificial

Projeto desenvolvido para a disciplina de **Inteligência Artificial**, do curso de Análise e Desenvolvimento de Sistemas do Instituto Federal do Piauí (IFPI), Campus Picos.

O projeto consiste na implementação de um software jogador de Jogo da Velha utilizando os algoritmos **Minimax** e **Minimax com Poda Alfa-Beta**, permitindo comparar o desempenho de ambos na tomada de decisões.

## 👨‍💻 Autores

- Tiago Moura e Silva
- Marcos Renan Costa Paiva

**Instituição:** Instituto Federal do Piauí (IFPI)  
**Curso:** Análise e Desenvolvimento de Sistemas  
**Disciplina:** Inteligência Artificial  
**Local:** Picos – PI

---

## 🎯 Objetivo do projeto

Desenvolver um software capaz de jogar Jogo da Velha utilizando algoritmos de busca adversarial, analisando as possibilidades de jogadas e escolhendo as melhores decisões.

O programa permite comparar o desempenho dos algoritmos considerando a quantidade de nós avaliados e o tempo necessário para encontrar uma jogada.

## ⚙️ Funcionalidades

- Modo **Humano x Computador**.
- Modo **Computador x Computador**.
- Escolha de quem inicia a partida.
- Seleção entre os algoritmos Minimax e Poda Alfa-Beta.
- Interface gráfica desenvolvida com Tkinter.
- Contabilização dos nós avaliados.
- Medição do tempo de execução da busca.
- Opção para iniciar ou reiniciar uma partida.

## 🧠 Algoritmos implementados

### 1. Minimax

O algoritmo Minimax analisa as possíveis jogadas até alcançar estados finais do jogo.

- **+1:** vitória da inteligência artificial.
- **-1:** derrota da inteligência artificial.
- **0:** empate.

A IA procura maximizar sua pontuação, enquanto considera que o adversário tentará minimizar esse resultado.

### 2. Poda Alfa-Beta

A poda Alfa-Beta é uma otimização do algoritmo Minimax.

Ela utiliza dois limites:

- **Alfa:** melhor valor garantido ao jogador maximizador.
- **Beta:** melhor valor garantido ao jogador minimizador.

Quando beta é menor ou igual a alfa, os demais ramos daquela busca podem ser descartados, reduzindo a quantidade de estados avaliados sem alterar o resultado minimax.

## 🛠️ Tecnologias utilizadas

- **Python:** linguagem de programação.
- **Tkinter:** construção da interface gráfica.
- **Time / perf_counter:** medição do tempo de execução.

## ▶️ Como executar o projeto

**1. Requisitos**

Ter o Python instalado no computador, com suporte ao Tkinter.

**2. Clonar o repositório**

```bash
git clone URL_DO_REPOSITORIO
```

**3. Entrar na pasta do projeto**

```bash
cd NOME_DO_REPOSITORIO
```

**4. Executar o programa**

```bash
python jogo_da_velha_ia.py
```

## 📊 Avaliação experimental

A comparação dos algoritmos foi realizada utilizando 56 posições válidas e não terminais, sendo oito posições para cada quantidade de casas vazias, de duas a oito.

Foram realizadas 112 medições, considerando os dois algoritmos em cada posição.

### Resultados obtidos

| Algoritmo | Nós médios | Tempo médio |
|---|---:|---:|
| Minimax | 9.939,2 | 0,010204 s |
| Alfa-Beta | 644,9 | 0,000776 s |

### Análise dos resultados

- A poda Alfa-Beta reduziu aproximadamente **93,51%** dos nós avaliados.
- Houve redução de aproximadamente **92,39%** no tempo médio de execução.
- Os dois algoritmos encontraram os mesmos valores de avaliação nas posições testadas.

Os resultados demonstram que a poda Alfa-Beta reduz significativamente o custo da busca, preservando a qualidade da decisão do Minimax.

## 📁 Estrutura do projeto

```text
jogo-da-velha-ia/
│
├── jogo_da_velha_ia.py
├── README.md
└── Relatorio_Jogo_da_Velha_SBC.pdf
```

## 📄 Relatório acadêmico

O relatório apresenta:

- Formulação do problema.
- Apresentação do software.
- Explicação dos algoritmos implementados.
- Metodologia de avaliação.
- Gráficos de comparação.
- Análise dos resultados.
- Conclusão.

## 📝 Conclusão

O projeto demonstrou, por meio da implementação e dos testes realizados, que o algoritmo Minimax permite encontrar decisões ótimas para o Jogo da Velha.

A poda Alfa-Beta mantém a avaliação minimax e reduz significativamente o esforço computacional, tornando a busca mais eficiente.

A atividade possibilitou aplicar conceitos de Inteligência Artificial, busca adversarial e análise comparativa de algoritmos.

---

**Instituto Federal do Piauí – IFPI | Campus Picos**  
**Análise e Desenvolvimento de Sistemas | Inteligência Artificial**  
**2026**
