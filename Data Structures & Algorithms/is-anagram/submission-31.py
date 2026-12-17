class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
    
        letters = {}

        for c in s:
            if c not in letters:
                letters[c] = 0
            letters[c] +=1

        print(letters)
        for c in t:
            if c not in letters:
                return False
            letters[c] -= 1
            if letters[c] < 0:
                return False
            
        return max(letters.values()) == 0 
            # aa, a
    """
    letters.items()
    for key, value in letters.items():

    [[key, value]...]

    letters.keys()
    [keys]

    letters.values()
    [values]

    max()
    min()
    sum()
    """

