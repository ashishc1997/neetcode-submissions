from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        ## Brute Force Approach
        # curr_max = max(nums[0:k])
        # res = []
        # res.append(curr_max)
        # for i in range(1,len(nums)-k+1):
        #     window = nums[i:i+k]
        #     # Check if current max is in window
        #     if curr_max in window:
        #         # Compare if the newly added value greater the cur max
        #         if window[-1]>curr_max:
        #             curr_max = window[-1]
        #         res.append(curr_max)
        #     else:
        #         # if not then we recalculate curr_max
        #         curr_max = max(window)
        #         res.append(curr_max)
        # return res

        # Using deque

        l,r = 0,0
        res = []
        q = deque() # we will stores indexes here not the values

        while r<len(nums):
            ## We want to append the index of r in the right most value is smaller then the number we are dealing with

            while q and nums[q[-1]] < nums[r]:
                q.pop()
            
            q.append(r)

            ## Remove the left index from queue when it goes out of bounds
            if l>q[0]:
                q.popleft()
            
            ## Append the values when the required window size is achieved
            if (r+1)>=k:
                res.append(nums[q[0]])
                l += 1
            r += 1
        
        return res

