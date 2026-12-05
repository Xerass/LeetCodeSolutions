class Solution:
    def resultingString(self, s: str) -> str:
        #text book stack solution
        #add into stack, if prev is s == s - 1 then we pop 2, else keep going

        def is_consecutive(a, b):
            #they just need to be within 1 or exactly 25 spaces between (abs so both left and right cases are caught)
            diff = abs(ord(a) - ord(b))
            if diff == 1 or diff == 25:
                return True
            return False
        
        stack = []

        for char in s:
            if stack and is_consecutive(char, stack[-1]):
                #remove since they are consecutive (removes the one already in and we dont add the one making it consecutive)
                stack.pop()
            #else append
            else:
                stack.append(char)

        return "".join(stack)
