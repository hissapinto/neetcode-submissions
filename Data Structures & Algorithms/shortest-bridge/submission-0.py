class Solution:
    def shortestBridge(self, grid: List[List[int]]) -> int:
        # Criar auxiliares
        n = len(grid)
        nb = [[0,-1], [0, 1], [-1, 0], [1, 0]] #vizinhos
        island = set() # marcar quem foi visitado

        def invalid(i, j):
            return i < 0 or i == n or j < 0 or j == n

        # Encontrar toda a primeira ilha -> guardar em um set
        def dfs(r, c):
            if invalid(r, c) or not grid[r][c] or (r, c) in island:
                return

            island.add((r, c))
            for i, j in nb:
                dfs(r + i, c + j)

        # Expandir a ilha para os lados em camadas ate encontrar a outra
        def bfs():
            q = deque(island) # fila para processar posiçoes em ordem
            resp = 0

            while q:
                # for para conseguir contar as camadas, len(q) marca a qtd de pos da camada atual
                for _ in range(len(q)):
                    r, c = q.popleft()

                    for i, j in nb: # verifica todos os vizinhos
                        curR = r + i
                        curC = c + j
                        if invalid(curR, curC) or (curR, curC) in island:
                            continue
                        if grid[curR][curC]: #achou outra ilha (1)
                            return resp

                        q.append((curR, curC)) # se nao: aumenta a camada
                        island.add((curR, curC)) # inclui nos visitados
                
                resp += 1

        for i in range(n):
            for j in range(n):
                if grid[i][j]: # achou o primeiro 1
                    dfs(i, j) # acha a ilha
                    return bfs() # retorna camadas










        