class Solution:
    def myPow(self, x: float, n: int) -> float:
    
        #fast pow can be done with recursion
        #simple rule: pow(x, n)
        #pow(x, n) = 1                          if n = 0
        #pow(x, n) = pow(x, n/2)²               if n is even
        #pow(x, n) = x · pow(x, (n−1)/2)²       if n is odd
        def fastPow(x, n):
            if n == 0:
                return 1

            #just pow(x, n/2) made to reuse    
            powed = fastPow(x, n//2)

            if n % 2 == 0:
                return powed * powed
            else:
                return x * powed * powed
        if n < 0:
            return 1 / fastPow(x, -n)
            
        return fastPow(x, n)
