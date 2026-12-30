class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = '##0707##'.join(s for s in strs)
        if not strs:
            return '##0909##'
        else:
            return encoded_string
    def decode(self, s: str) -> List[str]:
        if s == '##0909##':
            return []
        else:
            decoded_strs = s.split('##0707##')
            return decoded_strs
        

