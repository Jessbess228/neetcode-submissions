class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_map = defaultdict(int)
        t_map = defaultdict(int)

        if len(s) != len(t):
            return False
        for c in s:
            s_map[c] += 1
        for c in t:
            t_map[c] += 1
        for key in t_map.keys():
        
            if s_map[key] != t_map[key]:
                return False
        return True
        
         