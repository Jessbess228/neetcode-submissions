import string 
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        return self.countLetters(s) == self.countLetters(t)

    def countLetters(self, word: str) -> Dict[str, int]:
        alphabet = dict.fromkeys(string.ascii_letters, 0)
        for char in word:
            alphabet[char] += 1
        return alphabet
