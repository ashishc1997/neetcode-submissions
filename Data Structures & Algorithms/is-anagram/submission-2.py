class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        h_s = defaultdict(int)
        h_t = defaultdict(int)

        for i in range(len(s)):
            h_s[s[i]]+=1
            h_t[t[i]]+=1
        
        if h_s == h_t:
            return True
        else:
            return False
        