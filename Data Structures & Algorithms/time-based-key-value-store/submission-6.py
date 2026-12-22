class TimeMap:

    def __init__(self):
        self.store = defaultdict(list)
        

    def set(self, key: str, value: str, timestamp: int) -> None:

        self.store[key].append((timestamp, value))
        

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ''
        vals = self.store[key]

        l, r = 0, len(vals) - 1

        if timestamp < vals[0][0]:
            return ''

        while l < r:

            mid = (l + r) // 2

            if vals[mid][0] == timestamp:
                return vals[mid][1]
            
            if vals[mid][0] > timestamp:
                r = mid
            else:
                l = mid + 1

        #print(vals[l][0], timestamp, vals)
        if vals and vals[l][0] > timestamp:
            l -= 1
        
        if l == -1:
            return -1

        return vals[l][1]

            


        
        
