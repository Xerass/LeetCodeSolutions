class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
    #literally the same as combinations we just save at every turn
        results = []
        current = []

        def backtrack(start):
            results.append(current[:])

            #no k to fill so just take up to every single possible digit
            for i in range(start, len(nums)):
                current.append(nums[i])
                backtrack(i + 1)
                current.pop()
        
        backtrack(0)
        return results
