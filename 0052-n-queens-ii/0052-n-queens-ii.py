class Solution:
    def totalNQueens(self, n: int) -> int:
        cols = set()
        diag = set()      
        anti_diag = set()
        
        def backtrack(r):
            if r == n:
                return 1
            
            count = 0
            for c in range(n):
                if c in cols or (r - c) in diag or (r + c) in anti_diag:
                    continue
                
                cols.add(c); diag.add(r - c); anti_diag.add(r + c)
                count += backtrack(r + 1)
                cols.remove(c); diag.remove(r - c); anti_diag.remove(r + c)
            
            return count
        return backtrack(0)