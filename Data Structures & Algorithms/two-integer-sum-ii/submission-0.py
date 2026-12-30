class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        for i in range(len(numbers)):
            temp = target-numbers[i]
            l = i+1
            r = len(numbers) - 1
            while l<=r:
                mid = int((l+r)/2)
                if temp == numbers[mid]:
                    return [i+1,mid+1]
                elif temp<numbers[mid]:
                    r = mid-1
                else:
                    l = mid+1