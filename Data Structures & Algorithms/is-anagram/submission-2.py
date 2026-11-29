class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False
        
        sVals = {}
        tVals = {}

        for i in range(len(s)):
            sVals[s[i]] = 1 + sVals.get(s[i], 0)
            tVals[t[i]] = 1 + tVals.get(t[i], 0) 
        return sVals == tVals
        