class Solution:
    def validPalindrome(self, s: str) -> bool:
        # keep pointers left and right
        # whenever don't match, check for the palindromicity of two strings
        def check_pal(l1, r1):
            while l1 < r1:
                if s[l1] != s[r1]:
                    return False
                l1 += 1
                r1 -= 1
            return True
        l, r = 0, len(s)-1
        while l < r:
            if s[l] != s[r]:
                return check_pal(l+1, r) or check_pal(l, r-1)
            l += 1
            r -= 1
        return True