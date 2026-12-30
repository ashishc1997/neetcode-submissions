class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        sub_str = ''
        longest = 0
        for ch in s:
            if ch not in sub_str:
                sub_str += ch
                longest = max(len(sub_str),longest)
            else:
                idx = sub_str.find(ch)
                sub_str = sub_str[idx+1:]
                sub_str += ch
        
        return longest
        