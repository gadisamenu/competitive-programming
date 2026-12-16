/*
 * Find All Groups of Farmland (Medium)
 * Tags: Array, Depth-First Search, Breadth-First Search, Matrix
 * Runtime: 238 ms, Memory: 50.5 MB
 * LeetCode: https://leetcode.com/problems/find-all-groups-of-farmland/
 */
class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        visited = set()
        rows = len(land)
        cols = len(land[0])
        answers = []

        isValidLand = lambda x,y: True if x < rows and y < cols and (x,y) not in visited and land[x][y] else False

        def dfs(row, col):
            visited.add((row, col))
            endRow = row
            endCol = col

            if isValidLand(row+1, col):
                endRow, endCol = dfs(row+1, col)
                
            if isValidLand(row, col+1):
                curRow, curCol = dfs(row, col+1)
                if curRow > endRow: endRow = curRow
                if curCol > endCol: endCol = curCol
            
            return endRow, endCol

        for row in range(rows):
            for col in range(cols):
                if (row, col) not in visited:
                    if land[row][col] == 1:
                        endRow, endCol = dfs(row, col)
                        answers.append([row,col,endRow, endCol ])
        return answers

  