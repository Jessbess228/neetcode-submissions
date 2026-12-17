class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        #check length same
        #hash map counts occurrances of each letter

        #iterate through hash map s and check it has correct ltters and also same length

        if len(s) != len(t):
            return False

        countS, countT = {}, {} #how to make 2 hashmaps

        for i in range(len(s)):
            countS[s[i]] = 1 + countS.get(s[i], 0) 
            countT[t[i]] = 1 + countT.get(t[i], 0)
        #check counts are the same
        for c in countS:
            if countS[c] != countT.get(c,0):
                return False
        return True

        