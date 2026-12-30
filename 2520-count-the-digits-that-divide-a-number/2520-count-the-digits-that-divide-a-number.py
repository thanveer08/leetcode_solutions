class Solution:
    def countDigits(self, num: int) -> int:
        count = 0
        cuck = num
        while num>0:
            digit = num%10
            num = num//10
            if cuck%digit == 0:
                count += 1
            
        return count


        