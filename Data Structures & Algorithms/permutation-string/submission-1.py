class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)>len(s2):
            return False
        
        s1_map = defaultdict(int)
        for ch in s1:
            s1_map[ch]+=1

        win = len(s1)
        
        for i in range(len(s2)-win+1):
            sub_str = s2[i:i+win]
            map_2 = defaultdict(int)
            for ch in sub_str:
                map_2[ch] += 1
            if s1_map == map_2:
                return True
        
        return False
        