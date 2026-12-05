class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        rows, cols = len(grid), len(grid[0])
        def inbound(row, col):
            return 0 <= row < rows and 0 <= col < cols

        def bfs(i, j):
            
            visited = [[0 for _ in range(cols)] for _ in range(rows)]
            q = deque([(i, j)])
            cur = 0
            while q:

                for _ in range(len(q)):
                    i, j = q.popleft()
                    if grid[i][j] == 2:
                        return cur

                    for x, y in directions:
                        newX = i + x
                        newY = j + y
                        if inbound(newX, newY) and grid[newX][newY] and not visited[newX][newY]:
                            q.append((newX, newY))
                            visited[newX][newY] = 1
                cur += 1

        res = 0
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    steps = bfs(i, j)
                    if not steps:
                        return -1

                    res = max(res, steps)

        return res


        




