class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        ## Approcah 1 - O((m+n)log(m+n))
        # merged = sorted(nums1 + nums2)
        # n = len(merged)
        # if n % 2 == 0:
        #     return (merged[n//2 - 1] + merged[n//2]) / 2
        # else:
        #     return merged[n//2]

        ## Approach 2 - two pointer O(log(m+n))

        m = len(nums1)
        n = len(nums2)

        total = m+n
        i,j = 0,0
        cur,prev = 0,0

        loop = (total//2)+1
        for _ in range(loop):
            prev = cur

            if i<m and (j>=n or nums1[i]<nums2[j]):
                cur = nums1[i]
                i+=1
            else:
                cur = nums2[j]
                j+=1
        
        if total%2 == 0:
            return (cur+prev)/2
        else:
            return cur

        