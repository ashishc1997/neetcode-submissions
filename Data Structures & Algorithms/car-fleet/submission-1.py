class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pos_spe = list(zip(position,speed))
        pos_spe.sort(key=lambda x: x[0],reverse=True)

        stack = []

        for i in pos_spe:
            p = i[0]
            s = i[1]
            d = target-p
            t = d/s
            if not stack:
                stack.append(t)
            elif t > stack[-1]: # Car arrives later
                stack.append(t)
            else: # Dont append to stack
                pass
        return len(stack)
        