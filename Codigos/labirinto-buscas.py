import heapq
import time
from collections import deque

# 0 livre 1 parede

# LABIRINTO = [
#     [0, 1, 0, 0, 0, 0],
#     [0, 1, 0, 1, 1, 0],
#     [0, 0, 0, 0, 1, 0],
#     [1, 1, 1, 0, 1, 0],
#     [0, 0, 0, 0, 0, 0]
# ]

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

LINHAS = len(LABIRINTO)
COLUNAS = len(LABIRINTO[0])

OBJETIVO = (20, 9)

MOVIMENTOS = [(-1,0),(1,0),(0,-1),(0,1)]

def valido(pos):
    x, y = pos
    return 0 <= x < LINHAS and 0 <= y < COLUNAS and LABIRINTO[x][y] == 0

def reconstruir_caminho(pais, inicio, fim):
    caminho = []
    atual = fim
    while atual != inicio:
        caminho.append(atual)
        atual = pais[atual]
    caminho.append(inicio)
    return list(reversed(caminho))

def bfs(inicio):
    fila = deque([inicio])
    visitados = {inicio}
    pais = {}

    inicio_tempo = time.time()

    while fila:
        atual = fila.popleft()

        if atual == OBJETIVO:
            fim_tempo = time.time()
            caminho = reconstruir_caminho(pais, inicio, atual)
            return caminho, len(visitados), len(caminho)-1, fim_tempo - inicio_tempo

        for dx, dy in MOVIMENTOS:
            vizinho = (atual[0]+dx, atual[1]+dy)
            if valido(vizinho) and vizinho not in visitados:
                visitados.add(vizinho)
                pais[vizinho] = atual
                fila.append(vizinho)

    return None, len(visitados), 0, 0

def dfs(inicio):
    pilha = [inicio]
    visitados = {inicio}
    pais = {}

    inicio_tempo = time.time()

    while pilha:
        atual = pilha.pop()

        if atual == OBJETIVO:
            fim_tempo = time.time()
            caminho = reconstruir_caminho(pais, inicio, atual)
            return caminho, len(visitados), len(caminho)-1, fim_tempo - inicio_tempo

        for dx, dy in MOVIMENTOS:
            vizinho = (atual[0]+dx, atual[1]+dy)
            if valido(vizinho) and vizinho not in visitados:
                visitados.add(vizinho)
                pais[vizinho] = atual
                pilha.append(vizinho)

    return None, len(visitados), 0, 0

def h_manhattan(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])


def h_euclidiana(a, b):
    return ((a[0]-b[0])**2 + (a[1]-b[1])**2) ** 0.5


def h_zero(a, b):
    return 0

def astar(inicio, heuristica):
    fila = []
    heapq.heappush(fila, (0, inicio))
    g = {inicio: 0}
    pais = {}
    visitados = set()

    inicio_tempo = time.time()

    while fila:
        _, atual = heapq.heappop(fila)
        visitados.add(atual)

        if atual == OBJETIVO:
            fim_tempo = time.time()
            caminho = reconstruir_caminho(pais, inicio, atual)
            return caminho, len(visitados), len(caminho)-1, fim_tempo - inicio_tempo

        for dx, dy in MOVIMENTOS:
            vizinho = (atual[0]+dx, atual[1]+dy)
            if not valido(vizinho):
                continue

            novo_custo = g[atual] + 1

            if vizinho not in g or novo_custo < g[vizinho]:
                g[vizinho] = novo_custo
                f = novo_custo + heuristica(vizinho, OBJETIVO)
                heapq.heappush(fila, (f, vizinho))
                pais[vizinho] = atual

    return None, len(visitados), 0, 0

def main():
    # print("LABIRINTO:")
    # for linha in LABIRINTO:
    #     print(linha)

    inicio = (0, 9)

    print("\nEscolha o algoritmo:")
    print("1 - BFS")
    print("2 - DFS")
    print("3 - A* Manhattan")
    print("4 - A* Euclidiana")
    print("5 - A* Heurística Zero")

    opcao = input("Escolha: ")

    if opcao == "1":
        tempos = []
        for _ in range(1000):
            # print("iteracao: ", _)
            caminho, nos, profundidade, tempo = bfs(inicio)
            tempos.append(tempo)
        tempo_medio = sum(tempos) / len(tempos)
        nome = "BFS"

    elif opcao == "2":
        tempos = []
        for _ in range(1000):
            # print("iteracao: ", _)
            caminho, nos, profundidade, tempo = dfs(inicio)
            tempos.append(tempo)
        tempo_medio = sum(tempos) / len(tempos)
        nome = "DFS"

    elif opcao == "3":
        tempos = []
        for _ in range(1000):
            # print("iteracao: ", _)
            caminho, nos, profundidade, tempo = astar(inicio, h_manhattan)
            tempos.append(tempo)
        tempo_medio = sum(tempos) / len(tempos)
        nome = "A* Manhattan"

    elif opcao == "4":
        tempos = []
        for _ in range(1000):
            # print("iteracao: ", _)
            caminho, nos, profundidade, tempo = astar(inicio, h_euclidiana)
            tempos.append(tempo)
        tempo_medio = sum(tempos) / len(tempos)
        nome = "A* Euclidiana"

    elif opcao == "5":
        tempos = []
        for _ in range(1000):
            # print("iteracao: ", _)
            caminho, nos, profundidade, tempo = astar(inicio, h_zero)
            tempos.append(tempo)
        tempo_medio = sum(tempos) / len(tempos)
        nome = "A* Heurística Zero"

    else:
        print("Opção inválida!")
        return

    print(f"\nMétodo: {nome}")
    print(f"Caminho encontrado: {caminho}")
    print(f"Tamanho do caminho: {len(caminho)}")
    print(f"Nós visitados: {nos}")
    print(f"Profundidade da solução: {profundidade}")
    # print(f"Tempo de execução: {tempo:.6f} segundos")
    print(f"Tempo médio de execução: {tempo_medio:.6f} segundos")

main()