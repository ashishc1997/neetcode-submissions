class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map_dict = defaultdict(list)

        for i,w in enumerate(strs):
            w = sorted(w)
            w = ''.join(w)
            map_dict[w].append(strs[i])
        
        return list(map_dict.values())
        
        

        