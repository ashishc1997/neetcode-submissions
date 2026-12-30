class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map_ = dict()
        for i in range(len(nums)):
            _ = target-nums[i]
            map_[_] = i 

        for i,n in enumerate(nums):
            if n in map_:
                j = map_[n]
                if i != j:
                    return [i,j]
                