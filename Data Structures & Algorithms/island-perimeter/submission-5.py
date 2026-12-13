class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        visited = set()
        def bfs(i, j):
            q = deque([(i, j)])
            visited.add((i, j))
            total = 0
            while q:
                r, c = q.popleft()
                total += 4
                for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    if 0 <= r + dr < m and 0 <= c + dc < n:
                        if grid[r+dr][c+dc] == 1:
                            total -= 1
                            if (r+dr, c+dc) not in visited:
                                q.append((r+dr, c+dc))
                                visited.add((r+dr, c+dc))
            return total

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    return bfs(i, j)
        return 0
