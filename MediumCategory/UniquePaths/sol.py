class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        #looked like a graph problem, but since any point up to x,y can only be reached by the point above and below it
        #so we literally just add the ways to get to the cell above it and to the left of it, and it should work
        
        #since we only need the one above and to the left we can actually just keep one row of values
        #we add left steps[n-1] and steps[n] (previous above)
        steps = [1] * n

        #just iterate over the rows
        for _ in range(1,m):
            #iterate over the cols in the rows
            for j in range(1, n):
                steps[j] = steps[j-1] + steps[j]
        
        #return the final entry
        return steps[-1]

