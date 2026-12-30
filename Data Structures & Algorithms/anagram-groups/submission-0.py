class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map_dict = defaultdict(list)

        for i,w in enumerate(strs):
            w = sorted(w)
            w = ''.join(w)
            map_dict[w].append(i)
        
        result = []
        for v in map_dict.values():
            _ = [strs[i] for i in v]
            result.append(_)
        
        return result
        
        

        