class Solution:
    def trap(self, height: List[int]) -> int:
        
        # Approach 1 - Prefix Lmax and Rmax
        '''
        The water traps at any point if the wall on the left and on the right is higher then the wall on the index we are at.
        So we first traverse from left to right check what the left most highest wall was and then right to left to check right most highest wall was.
        So finally at any index we check the lmax, rmax and make the water calc
        '''
        n = len(height)
        l_max = [0]*n
        r_max = [0]*n

        l_max[0] = height[0] # First one is always the lmax

        for i in range(1,n):
            l_max[i] = max(l_max[i-1],height[i])

        r_max[n-1] = height[n-1]

        for i in range(n-2,-1,-1):
            r_max[i] = max(r_max[i+1],height[i])

        
        res = 0

        for i in range(n):
            res += min(l_max[i],r_max[i])-height[i]
        
        return res

        ## Approach 2 - Two Pointer Approach
        '''
        This approach also needs us to keep a track of track of lmax and rmax 
        '''
        # l,r = 0, len(height)-1
        # lmax = height[l]
        # rmax = height[r]
        # res = 0
        # while l<r:
        #     if lmax<rmax:
        #         l+=1
        #         lmax = max(lmax,height[l])
        #         res += lmax-height[l]
        #     else:
        #         r-=1
        #         rmax = max(rmax,height[r])
        #         res += rmax-height[r]
        
        # return res








