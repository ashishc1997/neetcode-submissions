class Solution:
    def isHappy(self, n: int) -> bool:
        def sos(n):
            digits = [int(i) for i in str(n)] 
            a = 0
            for d in digits:
                a+= d**2
            return a
        
        next_num = n
        seen = []
        while True:
            next_num = sos(next_num)
            if next_num == 1:
                return True
            else:
                if next_num not in seen:
                    seen.append(next_num)
                else:
                    return False
        