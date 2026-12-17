class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
         
        anagrams = defaultdict(list)

        for string in strs:
            sortedstring = "".join(sorted(string))
            anagrams[sortedstring].append(string)

        return anagrams.values()