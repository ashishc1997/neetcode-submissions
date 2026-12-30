class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l,r = 0, len(nums)-1
        if len(nums)==1:
            if nums[0] == target:
                return 0
            else:
                return -1

        def binary_search(lis,left,right,t):
            
           
            while left<=right:
                mid = (left+right)//2
                print(f'Second Loop {left,right,mid}')
                if lis[mid] == t:
                    return mid
                elif lis[mid]<t:
                    left = mid + 1
                else:
                    right = mid - 1
            return -1
        while l<=r:
            mid = (l+r)//2
            print(l,r,mid)
            if nums[l]<=nums[mid]: # Left part is sorted
                # Check if the target is here
                if target>=nums[l] and target <= nums[mid]:
                    a = binary_search(nums,l,mid,target)
                    return a
                else:
                    l = mid+1
            else: # right part is sorted
                if target>= nums[mid] and target<=nums[r]:
                    a = binary_search(nums,mid,r,target)
                    return a
                else:
                    r = mid-1
        return -1
            
        