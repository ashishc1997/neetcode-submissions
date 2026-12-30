class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        ans = []
        # if len(nums) == 3:
        #     if sum(nums) == 0:
        #         ans.append(nums)
        #         return ans
        #     else:
        #         return ans
        for i in range(len(nums)-2):
            j = i+1
            k = len(nums)-1
            while j<k:
                cur_sum = nums[i]+nums[j]+nums[k]
                if cur_sum == 0:
                    t = [nums[i],nums[j],nums[k]]
                    if t not in ans:
                        ans.append(t)
                    j += 1
                elif cur_sum > 0:
                    k -= 1
                else:
                    j += 1
        return ans

        