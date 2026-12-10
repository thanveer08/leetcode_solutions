class Solution:
    def firstUniqChar(self, s: str) -> int:
        seen = {}
        for ind in s:
            if ind not in seen:
                seen[ind] =1
            else:
                seen[ind] +=1

        for i,j in enumerate(s):
            if seen[j] == 1:
                return i
        return -1                     
        