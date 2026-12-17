class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        #check length same
        #hash map counts occurrances of each letter

        #iterate through hash map s and check it has correct ltters and also same length

        if len(s) != len(t):
            return False

        #how to make 2 hashmaps w/ default sttings
        countS, countT = defaultdict(int), defaultdict(int) 
        #count letters and store in hashmap
        for i in range(len(s)):
            countS[s[i]] += 1
            countT[t[i]] += 1
        #check counts are the same
        for c in countS:
            if countS[c] != countT[c]:
                return False
        return True

        