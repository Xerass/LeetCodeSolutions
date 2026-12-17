class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        
        results = []
        current = []

        def backtrack(start):
            if len(current) == k:
                results.append(current[:])
                return

            #we can prune early since anything beyond n - (k - len(current)) + 2 would have already been used
            for num in range(start, n - (k- len(current)) + 2):
                current.append(num)
                backtrack(num + 1)
                current.pop()
            
        backtrack(1)
        return results
