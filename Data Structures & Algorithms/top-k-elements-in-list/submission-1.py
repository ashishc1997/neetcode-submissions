class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map_ = defaultdict(int)
        for n in nums:
            map_[n] += 1
        res = []

        sorted_map = dict(sorted(map_.items(),key = lambda item: int(item[1]),reverse=True))

        res = list(sorted_map.keys())
        res = res[:k]

        return res

