class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def time_taken(piles,speed):
            total = 0
            for p in piles:
                if p%speed == 0:
                    total += p//speed
                else:
                    total += (p//speed)+1
            return total
        
        min_s = 1
        max_s = max(piles)
        ideal_speed = float('infinity')
        while min_s<=max_s:
            mid = (min_s+max_s)//2
            t = time_taken(piles,mid)
            if t>h: # Need to increase the speed
                min_s = mid+1
            else: # we can eat a bit slowly but this solution is a viable one
                max_s = mid-1
                ideal_speed = min(ideal_speed,mid)
        return ideal_speed

        