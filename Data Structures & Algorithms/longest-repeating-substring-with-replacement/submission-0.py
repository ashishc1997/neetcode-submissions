class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        '''
        The main idea is given we only need to report max substring - we actually nvere have to make any replacements
        For every window length we identify whos is the max occuring character
        Then we decide the window length - substract it and check if it is less then k
        If yes we are allowed to do it and its a valid substring and we record its length
        If not we move the pointer on the left update the count and go ahead
        '''
        def is_valid_substr(count_f,lw,k):
            max_f = max(count_f.values())
            if lw-max_f<=k:
                return True
            else:
                return False
        
        ## Sliding window approach

        l = r = 0
        count_f = defaultdict(int)
        max_res = 0
        for r in range(len(s)):
            lw = r-l+1
            count_f[s[r]] += 1
            ## check if the subsring is valid
            if is_valid_substr(count_f,lw,k):
                res = lw
                max_res = max(max_res,res)
            else:
                count_f[s[l]] -= 1
                l+=1
        
        return max_res



        