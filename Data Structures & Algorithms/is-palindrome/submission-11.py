class Solution:
    def isPalindrome(self, s: str) -> bool:
        # on a char c --- c.isalpha() will be true if it is alphanumerical
        # look at the topic on the road map
        s = s.lower()
        left = 0
        right = len(s)-1
        while left < right:
            while left < right and not s[left].isalnum():
                left += 1
            while left < right and not s[right].isalnum():
                right -= 1
            if s[left] != s[right]:
                return False
            left+=1
            right-=1
        print(s)
        return True


