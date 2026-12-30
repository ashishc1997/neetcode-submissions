class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        map_dict = {']':'[',')':'(','}':'{'}

        for ch in s:
            if ch in map_dict.values():
                stack.append(ch)
            else:
                if not stack:
                    return False
                else:
                    if stack.pop() != map_dict[ch]:
                        return False
        
        if not stack:
            return True
        else:
            return False
        