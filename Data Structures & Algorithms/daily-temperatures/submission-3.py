class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        ans = []
        ## Brute force approach
        # for i in range(n):
        #     c = 1
        #     j = i+1
        #     while j<n:
        #         if temperatures[j]>temperatures[i]:
        #             break
        #         else:
        #             c+=1
        #             j+=1
        #     if j == n:
        #         ans.append(0)
        #     else:
        #         ans.append(c)
        # return ans

        ## Stack Approach
        stack = []
        ans = [0]*len(temperatures)

        for i,t in enumerate(temperatures):
            while stack and stack[-1][1]<t:
                idx,temp = stack.pop()
                ans[idx] = i-idx
            stack.append([i,t])
        return ans


                


        