class TimeMap:

    def binary_search(self,key,ts):
        lis = self.keystore[key]
        l = 0
        r = len(lis)-1
        last_seen = -1
        while l<=r:
            mid = (l+r)//2
            if lis[mid][0] == ts:
                return lis[mid][-1]
            elif lis[mid][0] > ts:
                r = mid-1
            else:
                last_seen = max(last_seen,mid)
                l = mid+1
        if last_seen == -1:
            return ''
        else:
            return lis[last_seen][-1]


    def __init__(self):
        self.keystore = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.keystore:
            self.keystore[key] = []
        self.keystore[key].append([timestamp,value])
    
    def get(self, key: str, timestamp: int) -> str:
        if key not in self.keystore:
            return ''
        return self.binary_search(key,timestamp)


        

        
