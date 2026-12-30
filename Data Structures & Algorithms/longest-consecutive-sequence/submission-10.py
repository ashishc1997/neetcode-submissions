class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = list(set(nums))
        if len(nums) == 0:
            return 0
        min_ = min(nums)
        max_ = max(nums)

        ## Aproach 1 Brute force method
        # curr = min_
        # longest = 0
        # streak = 0
        # while curr<=max_:
        #     if curr in nums:
        #         streak+=1
        #         curr += 1
        #         longest = max(longest,streak)
        #     else:
        #         streak = 0
        #         curr += 1
        # return longest

        ## Approach 2 - Sorting

        nums = sorted(nums)

        longest_streak = 1
        streak = 1
        for i in range(len(nums)-1):
            if nums[i]+1 == nums[i+1]:
                streak += 1
                longest_streak = max(longest_streak,streak)
            else:
                streak = 1
        return longest_streak

        ## Approach 3 - Solving in O(n)

        # longest_streak = 1
        # streak = 1

        # for n in nums:
        #     if n-1 not in nums: #This is a new start to calculate strea
        #         curr = n
        #         while curr+1 in nums:
        #             streak+=1
        #             curr += 1
                
        #         longest_streak = max(longest_streak,streak)
        #         streak = 1
        
        # return longest_streak



        