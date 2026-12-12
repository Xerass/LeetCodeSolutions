class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max1 = max2 = 0 #track the 2 largest absolute values

        #iterate over array, look for 2 largest, dont care about who to replace
        #we can literally just swap it out with the biggest possible number

        for num in nums:
            can = abs(num)
            if can > max1:
                max1, max2 = can, max1
            elif can > max2:
                max2 = can
        
        #largest is always going to be positive, and we can choose the sign, so its always going to
        #be positive so skip the checking
        return max1 * max2 * 100000
