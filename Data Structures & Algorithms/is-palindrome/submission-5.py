import re

class Solution:
    def isPalindrome(self, s: str) -> str:
        # eduardo
        #build the string backwards and compare
        s_backward = ""
        s_clean = re.sub(r"[^a-zA-Z0-9]","", s).lower() #keep only letters
        for i in range(len(s_clean)):
            s_backward += s_clean[-i-1]

        if s_backward == s_clean:
            return True
        else:
            return False

        