class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        #USE A map to connect ) to (, check 
        bracketinfo = { ')': '(',']': '[','}' :'{'}
        for c in s:
            if c in bracketinfo and stack and bracketinfo[c] == stack[-1]:
                stack.pop()
            else:
                stack.append(c)
        return len(stack) == 0
#  ()) 


# ()
  

