class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        ## WITH DIVISON APPROACH

        if 0 not in nums:
            mul = 1
            for n in nums:
                mul = mul*n
            res = []
            for n in nums:
                res.append(int(mul/n))
            return res
        
        else:
            # first count number of 0s
            num_0 = 0
            mul_wo_0 = 1
            index_0 = []
            for i,n in enumerate(nums):
                if n == 0:
                    num_0 += 1
                    index_0.append(i)
                else:
                    mul_wo_0 = mul_wo_0*n
            if num_0>=2:
                return [0]*len(nums)
            else:
                res = [0]*len(nums)
                res[index_0[0]] = mul_wo_0
                return res


    
        # right_prod = []
        # for i,n in enumerate(nums):
        #     if i == 0:
        #         right_prod.append(n)
        #     else:
        #         right_prod.append(right_prod[i-1]*n)
        
        # left_prod = [0]*len(nums)
        # for i in range(len(nums)-1,-1,-1):
        #     if i == len(nums)-1:
        #         left_prod[i] = nums[len(nums)-1]
        #     else:
        #         left_prod[i] = left_prod[i+1]*nums[i]
        
        # res = []

        # for i in range(len(nums)):
        #     if i == 0:
        #         res.append(left_prod[i+1])
        #     elif i == len(nums)-1:
        #         res.append(right_prod[i-1])
        #     else:
        #         res.append(right_prod[i-1]*left_prod[i+1])

        # return res
            