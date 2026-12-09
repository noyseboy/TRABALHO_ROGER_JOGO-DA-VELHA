"""Jogo da Velha com Minimax e Poda Alfa-Beta.
Projeto didatico: IFPI - Analise e Desenvolvimento de Sistemas.
"""
import tkinter as tk
from tkinter import ttk, messagebox
from time import perf_counter

EMPTY = " "  # casa vazia
WIN_LINES = ((0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6))

def winner(board):
    for a,b,c in WIN_LINES:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return None

def terminal(board):
    return winner(board) is not None or EMPTY not in board

def score_terminal(board, ai_symbol):
    w = winner(board)
    if w == ai_symbol: return 1
    if w is not None: return -1
    return 0

def minimax(board, ai_symbol, current_symbol, stats=None):
    """Returns (score, best_move); terminal score: +1 win, -1 loss, 0 draw."""
    if stats is not None: stats["nodes"] += 1
    if terminal(board): return score_terminal(board, ai_symbol), None
    maximizing = current_symbol == ai_symbol
    best_score = -2 if maximizing else 2
    best_move = None
    for move in [i for i,v in enumerate(board) if v == EMPTY]:
        board[move] = current_symbol
        next_symbol = "O" if current_symbol == "X" else "X"
        score, _ = minimax(board, ai_symbol, next_symbol, stats)
        board[move] = EMPTY
        if maximizing and score > best_score:
            best_score, best_move = score, move
        elif not maximizing and score < best_score:
            best_score, best_move = score, move
    return best_score, best_move

def alphabeta(board, ai_symbol, current_symbol, alpha=-2, beta=2, stats=None):
    """Minimax with alpha-beta pruning; returns (score, best_move)."""
    if stats is not None: stats["nodes"] += 1
    if terminal(board): return score_terminal(board, ai_symbol), None
    maximizing = current_symbol == ai_symbol
    best_score = -2 if maximizing else 2
    best_move = None
    for move in [i for i,v in enumerate(board) if v == EMPTY]:
        board[move] = current_symbol
        next_symbol = "O" if current_symbol == "X" else "X"
        score, _ = alphabeta(board, ai_symbol, next_symbol, alpha, beta, stats)
        board[move] = EMPTY
        if maximizing:
            if score > best_score: best_score, best_move = score, move
            alpha = max(alpha, best_score)
        else:
            if score < best_score: best_score, best_move = score, move
            beta = min(beta, best_score)
        if beta <= alpha: break
    return best_score, best_move

class TicTacToeApp:
    def __init__(self, root):
        self.root = root
        root.title("Jogo da Velha - IA (Minimax / Alfa-Beta)")
        root.resizable(False, False)
        self.board = [EMPTY] * 9
        self.human = "X"
        self.ai = "O"
        self.mode = "human"
        self.game_over = False
        self.last_stats = {"nodes": 0, "seconds": 0.0}
        self.buttons = []
        self.mode_var = tk.StringVar(value="Humano x Computador")
        self.algorithm_var = tk.StringVar(value="Poda Alfa-Beta")
        self.starter_var = tk.StringVar(value="Humano")
        self.status = tk.StringVar(value="Escolha o modo e quem começa, depois clique em Iniciar.")
        self.stats_text = tk.StringVar(value="Nós avaliados: — | Tempo: —")
        self._build()

    def _build(self):
        frame = ttk.Frame(self.root, padding=12)
        frame.grid()
        ttk.Label(frame, text="JOGO DA VELHA COM INTELIGÊNCIA ARTIFICIAL", font=("Arial", 13, "bold")).grid(row=0,column=0,columnspan=3,pady=(0,10))
        ttk.Label(frame, text="Modo de jogo:").grid(row=1,column=0,sticky="w")
        mode = ttk.Combobox(frame, textvariable=self.mode_var, values=["Humano x Computador", "Computador x Computador"], state="readonly", width=27)
        mode.grid(row=1,column=1,columnspan=2,sticky="ew",pady=2)
        ttk.Label(frame, text="Algoritmo:").grid(row=2,column=0,sticky="w")
        algorithm = ttk.Combobox(frame, textvariable=self.algorithm_var, values=["Minimax", "Poda Alfa-Beta"], state="readonly", width=27)
        algorithm.grid(row=2,column=1,columnspan=2,sticky="ew",pady=2)
        ttk.Label(frame, text="Quem começa:").grid(row=3,column=0,sticky="w")
        starter = ttk.Combobox(frame, textvariable=self.starter_var, values=["Humano", "Computador"], state="readonly", width=27)
        starter.grid(row=3,column=1,columnspan=2,sticky="ew",pady=2)
        ttk.Button(frame, text="Iniciar / Reiniciar", command=self.start_game).grid(row=4,column=0,columnspan=3,sticky="ew",pady=8)
        board_frame = ttk.Frame(frame)
        board_frame.grid(row=5,column=0,columnspan=3)
        for i in range(9):
            b = tk.Button(board_frame, text="", width=5, height=2, font=("Arial", 24, "bold"), command=lambda pos=i:self.click(pos))
            b.grid(row=i//3,column=i%3,padx=3,pady=3)
            self.buttons.append(b)
        ttk.Label(frame, textvariable=self.status, wraplength=360, justify="center").grid(row=6,column=0,columnspan=3,pady=(8,3))
        ttk.Label(frame, textvariable=self.stats_text).grid(row=7,column=0,columnspan=3,pady=2)
        ttk.Button(frame, text="Sair", command=self.root.destroy).grid(row=8,column=0,columnspan=3,sticky="ew",pady=(8,0))

    def start_game(self):
        self.board = [EMPTY] * 9
        self.game_over = False
        self.mode = "human" if self.mode_var.get() == "Humano x Computador" else "auto"
        starter = self.starter_var.get()
        if self.mode == "human":
            if starter == "Humano": self.human, self.ai, current = "X", "O", "X"
            else: self.ai, self.human, current = "X", "O", "X"
            self.status.set(f"Você é {self.human}. Computador é {self.ai}. Sua vez: {self.human}." if current == self.human else f"Você é {self.human}. Computador é {self.ai}. Computador iniciando...")
        else:
            current = "X"
            self.status.set("Modo Computador x Computador. Partida iniciando...")
        self._draw()
        if current == self.ai and self.mode == "human": self.root.after(250, self.ai_move)
        if self.mode == "auto": self.root.after(250, self.auto_turn)

    def _draw(self):
        for i,b in enumerate(self.buttons):
            b.config(text=self.board[i], state="disabled" if self.board[i] != EMPTY or self.game_over or self.mode == "auto" else "normal")
        if self.game_over: 
            for b in self.buttons: b.config(state="disabled")

    def click(self, pos):
        if self.mode != "human" or self.game_over or self.board[pos] != EMPTY: return
        if winner(self.board) or terminal(self.board): return
        self.board[pos] = self.human
        self._draw()
        if self._check_end(): return
        self.status.set("Computador está pensando...")
        self.root.after(150, self.ai_move)

    def ai_move(self):
        if self.game_over: return
        stats = {"nodes":0}
        t0 = perf_counter()
        algorithm = minimax if self.algorithm_var.get() == "Minimax" else alphabeta
        _, move = algorithm(self.board, self.ai, self.ai, stats=stats)
        elapsed = perf_counter()-t0
        if move is not None: self.board[move] = self.ai
        self.last_stats = {"nodes":stats["nodes"],"seconds":elapsed}
        self.stats_text.set(f"Nós avaliados: {stats['nodes']:,} | Tempo: {elapsed:.6f} s".replace(",", "."))
        self._draw()
        if self._check_end(): return
        self.status.set(f"Sua vez ({self.human}).")

    def auto_turn(self):
        if self.game_over: return
        symbol = "X" if self.board.count("X") == self.board.count("O") else "O"
        stats = {"nodes":0}; start=perf_counter()
        algorithm = minimax if self.algorithm_var.get() == "Minimax" else alphabeta
        _, move = algorithm(self.board, symbol, symbol, stats=stats)
        elapsed=perf_counter()-start
        if move is not None: self.board[move]=symbol
        self.stats_text.set(f"Última jogada {symbol}: {stats['nodes']:,} nós, {elapsed:.6f} s".replace(",", "."))
        self._draw()
        if not self._check_end(): self.root.after(500, self.auto_turn)

    def _check_end(self):
        w=winner(self.board)
        if w:
            self.game_over=True; self._draw()
            if self.mode == "human": self.status.set("Você venceu!" if w==self.human else "Computador venceu!")
            else: self.status.set(f"Fim de jogo: {w} venceu!")
            return True
        if EMPTY not in self.board:
            self.game_over=True; self._draw(); self.status.set("Empate!"); return True
        return False

if __name__ == "__main__":
    root=tk.Tk()
    app=TicTacToeApp(root)
    root.mainloop()
