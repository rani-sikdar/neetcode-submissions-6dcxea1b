class Solution:
    def removeVowels(self, s: str) -> str:
        vowel=["a","e","i","o","u"]
        res=""
        for i in s:
            if i not in vowel:
                res+= i
        return res
