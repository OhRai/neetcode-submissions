class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        seen_1 = {}
        seen_2 = {}

        for letter in s:
            seen_1[letter] = 1 + seen_1.get(letter, 0)
        
        for letter in t:
            seen_2[letter] = 1 + seen_2.get(letter, 0)
        
        return seen_1 == seen_2