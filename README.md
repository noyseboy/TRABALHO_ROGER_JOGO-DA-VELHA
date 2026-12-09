# Jogo da Velha com IA - Minimax e Poda Alfa-Beta

## Descrição
Projeto acadêmico de Inteligência Artificial para o curso de Análise e Desenvolvimento de Sistemas (IFPI). Implementa um jogo da velha com dois algoritmos de busca adversarial: Minimax e Poda Alfa-Beta.

## Funcionalidades

### Algoritmos
- **Minimax**: Algoritmo de busca ótima para jogos de dois jogadores com informação perfeita
- **Poda Alfa-Beta**: Otimização do Minimax que reduz em até 50% o número de nós avaliados

### Modos de Jogo
1. **Humano x Computador**: Você joga contra a IA
2. **Computador x Computador**: Assistir duas IAs jogarem uma contra a outra

### Controles
- Selecionar modo de jogo (combobox)
- Escolher algoritmo (Minimax ou Poda Alfa-Beta)
- Definir quem começa (Humano ou Computador)
- Clicar nas casas do tabuleiro para fazer jogadas
- Botão "Iniciar / Reiniciar" para nova partida
- Botão "Sair" para fechar o programa

### Estatísticas durante o jogo
- **Nós avaliados**: Número de estados do jogo analisados pelo algoritmo
- **Tempo de execução**: Tempo em segundos para encontrar a melhor jogada

## Como Executar

### Pré-requisitos
- Python 3.x
- Bibliotecas Tk (geralmente já vem com Python)

### Instalação
1. Clone ou baixe este repositório
2. Execute o arquivo principal:

```bash
python jogo_da_velha_ia.py
```

### Rodando
- Doble clique no arquivo `jogo_da_velha_ia.py` ou execute no terminal
- A interface gráfica será aberta

## Detalhes Técnicos

### Estrutura do Jogo
- Tabuleiro com 9 posições (0-8)
- Linhas de vitória: linhas, colunas e diagonais
- Símbolos: "X" (humano) e "O" (IA)

### Algoritmos Implementados

**Minimax** (`minimax` function):
- Explora árvore de jogo completa
- Retorna score: +1 vitória IA, -1 derrota, 0 empate
- Sem poda: visita todos os nós possíveis

**Poda Alfa-Beta** (`alphabeta` function):
- Mesma lógica do Minimax
- Alpha: melhor score para Max (IA)
- Beta: melhor score para Min (humano)
- **Pruning**: para a busca quando beta <= alpha
- **Benefício**: visita cerca de metade dos nós do Minimax

### Estatísticas Coletadas
- Número total de nós avaliados
- Tempo de execução em segundos
- Comparativo entre algoritmos em diferentes posições do tabuleiro

## Relatórios

O projeto pode gerar dados para o relatório acadêmico:
- Estatísticas por algoritmo e modo de jogo
- Comparativo de performance (nós e tempo)
- Dados para gráficos de comparação Minimax vs Alfa-Beta

## Observações
- O jogo é perfeito: com otimos algoritmos, o empate é garantido em jogo ótimo
- A poda alfa-beta não altera o resultado, apenas reduz o custo computacional
- Funciona em qualquer sistema operacional com Python e Tkinter