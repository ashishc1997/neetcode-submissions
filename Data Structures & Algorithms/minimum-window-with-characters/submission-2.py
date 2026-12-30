class Solution:
    def minWindow(self, s: str, t: str) -> str:
        count_t = defaultdict(int)
        for ch in t:
            count_t[ch] += 1
        
        have,need = 0, len(count_t)

        reslen = float('infinity')
        res = [-1,-1]

        l = 0
        window = defaultdict(int)
        for r in range(len(s)):
            ch = s[r]
            window[ch]+=1
            #print(window)
            if ch in count_t and window[ch] == count_t[ch]:
                have += 1
            while have == need:
                len_ = r-l+1
                if len_<reslen:
                    reslen = len_
                    res = [l,r]
                window[s[l]] -= 1
                if s[l] in count_t and window[s[l]]<count_t[s[l]]:
                    have-=1
                l += 1

        
        if reslen == float('infinity'):
            return ''
        else:
            l,r = res
            return s[l:r+1]


        