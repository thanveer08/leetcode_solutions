class Solution:
    def checkString(self, s: str) -> bool:
        n = len(s)
        max_a = 0
        min_b = 1e8
        for ind in range(n):
            if s[ind] == "a":
                max_a = max(ind,max_a)
            if s[ind] == "b":
                min_b = min(min_b,ind)
        if max_a > min_b:
            return False
        else: return True                

        