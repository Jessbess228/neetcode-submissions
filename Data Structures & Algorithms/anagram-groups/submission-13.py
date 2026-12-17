
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mappingKeyToAnagramInStrs = defaultdict(list)
        for s in strs:
            label = "".join(sorted(s))   
            mappingKeyToAnagramInStrs[label].append(s)
        return list(mappingKeyToAnagramInStrs.values())

        # map [string] []string
       
            
        
    def checkSame(self, word1: str, word2: str) -> bool:

        return self.countLetters(word1) == self.countLetters(word2)

    def countLetters(self, word: str) -> Dict[str, int]: 
        # make an empty hashmap with all alphabet letters, 
        alphabet = dict.fromkeys(string.ascii_lowercase + string.punctuation, 0)
        # add symbols
        alphabet
        for char in word:
            alphabet[char] += 1

        return alphabet
        
     