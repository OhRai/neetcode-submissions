class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        seen_1 = {}
        seen_2 = {}

        for i in range(len(s)):
            seen_1[s[i]] = 1 + seen_1.get(s[i], 0)
            seen_2[t[i]] = 1 + seen_2.get(t[i], 0)
        
        return seen_1 == seen_2