class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        #PRETTY BLATANT: s[i] == s[n-1-i] comparison, so lets just start with that

        #since were searching mirrors we only need to go up to half
        n = len(s)
        for i in range((n+1) // 2):
            if s[i] == s[n-1-i]:
                return i
        
        return -1
