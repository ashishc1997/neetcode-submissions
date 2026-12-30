class Solution:
    def findMin(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        l,r = 0, len(nums)-1

        min_ = float('infinity')
        while l<=r:
            mid = (l+r)//2
            if nums[mid]>=nums[l]: #Left part is sorted
                cm = nums[l]
                min_ = min(min_,cm)
                l = mid+1
            else:
                cm = nums[mid]
                min_ = min(min_,cm)
                r = mid-1
        return min_
            
        