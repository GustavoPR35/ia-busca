import tkinter as tk
from tkinter import ttk, messagebox
import time
import heapq
from collections import deque

# ------------------------
# CONFIGURAÇÃO DO LABIRINTO (matriz)
# 0 = livre, 1 = parede
# Você pode editar essa matriz conforme necessidade
# ------------------------
LABIRINTO = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1],
    [1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1],
    [1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1],
    [1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1],
    [1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1],
    [1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1],
    [1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1],
    [1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1],
    [1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1],
    [1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1],
    [1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
]

ROWS = len(LABIRINTO)
COLS = len(LABIRINTO[0])

CELL_SIZE = 20
PADDING = 10

# Default goal
GOAL = (ROWS - 1, 9)

# ------------------------
# FUNÇÕES DE BUSCA (BFS, DFS, A*)
# ------------------------

def valido(pos, grid):
    x, y = pos
    return 0 <= x < ROWS and 0 <= y < COLS and grid[x][y] == 0

def reconstruir_caminho(pais, inicio, fim):
    caminho = []
    atual = fim
    while atual != inicio:
        caminho.append(atual)
        atual = pais.get(atual)
        if atual is None:
            return []  # sem caminho
    caminho.append(inicio)
    caminho.reverse()
    return caminho

def bfs(inicio, grid, moves):
    fila = deque([inicio])
    visitados = {inicio}
    pais = {}
    start = time.time()
    while fila:
        atual = fila.popleft()
        if atual == GOAL:
            tempo = time.time() - start
            caminho = reconstruir_caminho(pais, inicio, atual)
            return caminho, len(visitados), max(0, len(caminho)-1), tempo
        for dx, dy in moves:
            viz = (atual[0]+dx, atual[1]+dy)
            if valido(viz, grid) and viz not in visitados:
                visitados.add(viz)
                pais[viz] = atual
                fila.append(viz)
    return None, len(visitados), 0, time.time() - start

def dfs(inicio, grid, moves):
    pilha = [inicio]
    visitados = {inicio}
    pais = {}
    start = time.time()
    while pilha:
        atual = pilha.pop()
        if atual == GOAL:
            tempo = time.time() - start
            caminho = reconstruir_caminho(pais, inicio, atual)
            return caminho, len(visitados), max(0, len(caminho)-1), tempo
        for dx, dy in moves:
            viz = (atual[0]+dx, atual[1]+dy)
            if valido(viz, grid) and viz not in visitados:
                visitados.add(viz)
                pais[viz] = atual
                pilha.append(viz)
    return None, len(visitados), 0, time.time() - start

# Heurísticas
def h_manhattan(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def h_euclidiana(a, b):
    return ((a[0]-b[0])**2 + (a[1]-b[1])**2) ** 0.5

def h_zero(a, b):
    return 0

def astar(inicio, grid, moves, heuristica):
    open_heap = []
    heapq.heappush(open_heap, (0, inicio))
    g = {inicio: 0}
    pais = {}
    visitados = set()
    start = time.time()
    while open_heap:
        _, atual = heapq.heappop(open_heap)
        visitados.add(atual)
        if atual == GOAL:
            tempo = time.time() - start
            caminho = reconstruir_caminho(pais, inicio, atual)
            return caminho, len(visitados), max(0, len(caminho)-1), tempo
        for dx, dy in moves:
            viz = (atual[0]+dx, atual[1]+dy)
            if not valido(viz, grid):
                continue
            novo_g = g[atual] + 1
            if viz not in g or novo_g < g[viz]:
                g[viz] = novo_g
                f = novo_g + heuristica(viz, GOAL)
                heapq.heappush(open_heap, (f, viz))
                pais[viz] = atual
    return None, len(visitados), 0, time.time() - start

# ------------------------
# INTERFACE GRÁFICA (Tkinter)
# ------------------------

class LabirintoGUI:
    def __init__(self, root):
        self.root = root
        root.title("Labirinto - Algoritmos de Busca")
        self.grid = [row[:] for row in LABIRINTO]  # cópia
        self.start = None

        # Movimentos padrão (4 direções).
        self.moves_4 = [(-1,0),(1,0),(0,-1),(0,1)]

        self.alg_var = tk.StringVar(value="BFS")
        self.heur_var = tk.StringVar(value="Manhattan")

        self.canvas = tk.Canvas(root,
                                width=COLS*CELL_SIZE + 2*PADDING,
                                height=ROWS*CELL_SIZE + 2*PADDING,
                                bg="white")
        self.canvas.grid(row=0, column=0, columnspan=4, padx=10, pady=10)
        self.canvas.bind("<Button-1>", self.on_left_click)   # define start
        self.canvas.bind("<Button-3>", self.on_right_click)  # toggle wall

        # Controls
        ttk.Label(root, text="Algoritmo:").grid(row=1, column=0, sticky="w", padx=5)
        alg_menu = ttk.Combobox(root, textvariable=self.alg_var, state="readonly",
                                values=["BFS","DFS","A*"])
        alg_menu.grid(row=1, column=1, sticky="w")

        ttk.Label(root, text="Heurística (A*):").grid(row=2, column=0, sticky="w", padx=5)
        heur_menu = ttk.Combobox(root, textvariable=self.heur_var, state="readonly",
                                 values=["Manhattan","Euclidiana","Zero"])
        heur_menu.grid(row=2, column=1, sticky="w")

        run_btn = ttk.Button(root, text="Executar", command=self.run_search)
        run_btn.grid(row=1, column=3, padx=5)

        reset_btn = ttk.Button(root, text="Resetar Start/Caminho", command=self.reset_solution)
        reset_btn.grid(row=2, column=3, padx=5)

        instr = ("Instruções:\n"
                 "- Clique ESQUERDO em uma célula para definir o estado inicial.\n"
                 "- Clique DIREITO em uma célula para alternar parede/livre.\n"
                 "- Objetivo fixo em verde. Mude no código fonte se quiser, na variável GOAL.")
        ttk.Label(root, text=instr).grid(row=3, column=0, columnspan=4, pady=5)

        # Métricas
        self.metrics_text = tk.StringVar(value="Nós visitados: -   Profundidade: -   Tempo: -")
        ttk.Label(root, textvariable=self.metrics_text).grid(row=4, column=0, columnspan=4)

        self.draw_grid()

    def draw_grid(self, path=None, visited=None):
        self.canvas.delete("all")
        for i in range(ROWS):
            for j in range(COLS):
                x1 = PADDING + j*CELL_SIZE
                y1 = PADDING + i*CELL_SIZE
                x2 = x1 + CELL_SIZE
                y2 = y1 + CELL_SIZE
                fill = "white"
                if self.grid[i][j] == 1:
                    fill = "black"
                self.canvas.create_rectangle(x1, y1, x2, y2, fill=fill, outline="gray")
        # draw goal
        gx1 = PADDING + GOAL[1]*CELL_SIZE
        gy1 = PADDING + GOAL[0]*CELL_SIZE
        gx2 = gx1 + CELL_SIZE
        gy2 = gy1 + CELL_SIZE
        self.canvas.create_rectangle(gx1, gy1, gx2, gy2, fill="green", outline="gray")
        self.canvas.create_text((gx1+gx2)/2, (gy1+gy2)/2, text="G", fill="white", font=("Arial", 16, "bold"))

        # draw start
        if self.start:
            sx1 = PADDING + self.start[1]*CELL_SIZE
            sy1 = PADDING + self.start[0]*CELL_SIZE
            sx2 = sx1 + CELL_SIZE
            sy2 = sy1 + CELL_SIZE
            self.canvas.create_rectangle(sx1, sy1, sx2, sy2, fill="blue", outline="gray")
            self.canvas.create_text((sx1+sx2)/2, (sy1+sy2)/2, text="S", fill="white", font=("Arial", 16, "bold"))

        # draw visited (if provided)
        if visited:
            for (i,j) in visited:
                if (i,j) == self.start or (i,j) == GOAL:
                    continue
                if self.grid[i][j] == 0:
                    x1 = PADDING + j*CELL_SIZE + CELL_SIZE*0.2
                    y1 = PADDING + i*CELL_SIZE + CELL_SIZE*0.2
                    x2 = x1 + CELL_SIZE*0.6
                    y2 = y1 + CELL_SIZE*0.6
                    self.canvas.create_oval(x1, y1, x2, y2, fill="#f0f0f0", outline="")

        # draw path
        if path:
            for (i,j) in path:
                if (i,j) == self.start or (i,j) == GOAL:
                    continue
                x1 = PADDING + j*CELL_SIZE
                y1 = PADDING + i*CELL_SIZE
                x2 = x1 + CELL_SIZE
                y2 = y1 + CELL_SIZE
                self.canvas.create_rectangle(x1, y1, x2, y2, fill="yellow", outline="gray")
            # draw connecting lines
            for k in range(len(path)-1):
                i1,j1 = path[k]
                i2,j2 = path[k+1]
                cx1 = PADDING + j1*CELL_SIZE + CELL_SIZE/2
                cy1 = PADDING + i1*CELL_SIZE + CELL_SIZE/2
                cx2 = PADDING + j2*CELL_SIZE + CELL_SIZE/2
                cy2 = PADDING + i2*CELL_SIZE + CELL_SIZE/2
                self.canvas.create_line(cx1, cy1, cx2, cy2, width=4, capstyle=tk.ROUND, joinstyle=tk.ROUND)

    def on_left_click(self, event):
        # define start
        col = (event.x - PADDING) // CELL_SIZE
        row = (event.y - PADDING) // CELL_SIZE
        if 0 <= row < ROWS and 0 <= col < COLS:
            if self.grid[row][col] == 1:
                messagebox.showinfo("Inválido", "Não é possível definir o início em uma parede. Remova a parede primeiro (click direito).")
                return
            self.start = (row, col)
            self.reset_solution()
            self.draw_grid()

    def on_right_click(self, event):
        # toggle parede
        col = (event.x - PADDING) // CELL_SIZE
        row = (event.y - PADDING) // CELL_SIZE
        if 0 <= row < ROWS and 0 <= col < COLS:
            # não permita alternar o objetivo
            if (row, col) == GOAL:
                return
            # se estava start, remove start
            if self.start == (row, col):
                self.start = None
            self.grid[row][col] = 0 if self.grid[row][col] == 1 else 1
            self.reset_solution()
            self.draw_grid()

    def reset_solution(self):
        self.metrics_text.set("Nós visitados: -   Profundidade: -   Tempo: -")
        self.draw_grid()

    def run_search(self):
        if not self.start:
            messagebox.showinfo("Instrução", "Defina o estado inicial clicando com o botão esquerdo em uma célula.")
            return
        alg = self.alg_var.get()
        heur = self.heur_var.get()
        moves = self.moves_4

        heur_func = h_zero
        if heur == "Manhattan":
            heur_func = h_manhattan
        elif heur == "Euclidiana":
            heur_func = h_euclidiana
        elif heur == "Zero":
            heur_func = h_zero

        if alg == "BFS":
            caminho, nos, profundidade, tempo = bfs(self.start, self.grid, moves)
        elif alg == "DFS":
            caminho, nos, profundidade, tempo = dfs(self.start, self.grid, moves)
        elif alg == "A*":
            caminho, nos, profundidade, tempo = astar(self.start, self.grid, moves, heur_func)
        else:
            messagebox.showerror("Erro", "Algoritmo desconhecido.")
            return

        if caminho:
            self.draw_grid(path=caminho)
            self.metrics_text.set(f"Nós visitados: {nos}   Profundidade: {profundidade}   Tempo: {tempo:.6f}s")
        else:
            self.draw_grid()
            messagebox.showinfo("Resultado", "Nenhum caminho encontrado.")
            self.metrics_text.set(f"Nós visitados: {nos}   Profundidade: -   Tempo: {tempo:.6f}s")

# ------------------------
# MAIN
# ------------------------

def main():
    root = tk.Tk()
    app = LabirintoGUI(root)
    root.resizable(False, False)
    root.mainloop()

if __name__ == "__main__":
    main()
