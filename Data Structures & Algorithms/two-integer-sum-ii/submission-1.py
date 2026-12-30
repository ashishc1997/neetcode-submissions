class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        ## Approach 1 - Binary Search

        # for i in range(len(numbers)):
        #     temp = target-numbers[i]
        #     l = i+1
        #     r = len(numbers) - 1
        #     while l<=r:
        #         mid = int((l+r)/2)
        #         if temp == numbers[mid]:
        #             return [i+1,mid+1]
        #         elif temp<numbers[mid]:
        #             r = mid-1
        #         else:
        #             l = mid+1

        ## Approach 2 - Two Pointers 

        l,r = 0, len(numbers)-1

        while l<=r:
            cur_sum = numbers[l]+numbers[r]
            if cur_sum == target:
                return [l+1,r+1]
            elif cur_sum > target:
                r -= 1
            else:
                l += 1

                