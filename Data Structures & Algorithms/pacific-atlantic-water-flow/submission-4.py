class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        rows, cols = len(heights), len(heights[0])
        def inbound(row, col):
            return 0 <= row < rows and 0 <= col < cols

        pac = [[0 for _ in range(cols)] for _ in range(rows)]
        atl = [[0 for _ in range(cols)] for _ in range(rows)]
        for i in range(cols):
            pac[0][i] = 1
            atl[-1][i] = 1

        for i in range(rows):
            pac[i][0] = 1
            atl[i][-1] = 1

        def dfs(i, j, visited):

            visited[i][j] = 1
            for x, y in directions:
                newX, newY = i + x, j + y
                if inbound(newX, newY) and not visited[newX][newY] and heights[i][j] <= heights[newX][newY]:
                    dfs(newX, newY, visited)

        for i in range(cols):
            dfs(0, i, pac)
            dfs(rows - 1, i, atl)

        for i in range(rows):
            dfs(i, 0, pac)
            dfs(i, cols - 1, atl)
        
        ans = []
        for i in range(rows):
            for j in range(cols):
                if pac[i][j] == 1 and atl[i][j] == 1:
                    ans.append([i, j])

        return ans


            





