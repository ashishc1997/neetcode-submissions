class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        ans = [0]*len(temperatures) # Initiate a output of zeros
        stack = [] # Pair of temprate and index

        for i in range(len(temperatures)):
            while stack and stack[-1][1] < temperatures[i]:
                index,temp = stack.pop()
                ans[index] = i-index
            stack.append([i,temperatures[i]])
        return ans
        