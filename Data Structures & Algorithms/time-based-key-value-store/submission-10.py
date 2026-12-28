class TimeMap:

    def __init__(self):
        self.store = defaultdict(list)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        items = self.store[key]

        l, r = 0, len(items) - 1

        while l < r:
            mid = (l + r)// 2

            if items[mid][0] > timestamp:
                r = mid
            else:
                l = mid + 1

        if items and  items[l][0] > timestamp:
            l -= 1

        return items[l][1] if items and l != -1 else ''
    
            


        
        
