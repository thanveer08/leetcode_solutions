class Solution:
    def sumOfMultiples(self, n: int) -> int:
        cuck_list = []
        for iloveblackwoman in range(1,n+1):
            if iloveblackwoman%3 == 0 or iloveblackwoman%5==0 or iloveblackwoman%7 ==0:
                cuck_list.append(iloveblackwoman)
        return sum(cuck_list)
        