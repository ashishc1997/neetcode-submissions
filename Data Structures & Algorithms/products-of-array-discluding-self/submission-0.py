class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        right_prod = []
        for i,n in enumerate(nums):
            if i == 0:
                right_prod.append(n)
            else:
                right_prod.append(right_prod[i-1]*n)
        
        left_prod = [0]*len(nums)
        for i in range(len(nums)-1,-1,-1):
            if i == len(nums)-1:
                left_prod[i] = nums[len(nums)-1]
            else:
                left_prod[i] = left_prod[i+1]*nums[i]
        
        res = []

        for i in range(len(nums)):
            if i == 0:
                res.append(left_prod[i+1])
            elif i == len(nums)-1:
                res.append(right_prod[i-1])
            else:
                res.append(right_prod[i-1]*left_prod[i+1])

        return res
            