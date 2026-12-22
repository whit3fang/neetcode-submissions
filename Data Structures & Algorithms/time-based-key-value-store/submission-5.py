class TimeMap:

    def __init__(self):
        self.t_map = defaultdict(dict)
        

    def set(self, key: str, value: str, timestamp: int) -> None:

        if timestamp in self.t_map[key]:
            self.t_map[key][timestamp].append(value)
        else:
            self.t_map[key][timestamp] = [value]

        

    def get(self, key: str, timestamp: int) -> str:
        
        #print(self.t_map[key])
        timestamps = list(self.t_map[key].keys())
        l, r = 0, len(timestamps) - 1

        if timestamps and timestamp < timestamps[0]:
            return ''

        while l < r:
            mid = (l + r) // 2

            # if timestamps[mid] == timestamp:
            #     return self.t_map[key][timestamps[mid]][0]

            if timestamps[mid] > timestamp:
                r = mid
            else:
                l = mid + 1
        
        # if timestamps[l] not in self.t_map[key]:
        #     return ''
        # print(timestamp, timestamps[l])
        # print(timestamps)
        #print(l)
        l = l if timestamps and timestamp >= timestamps[l] else l - 1

        if l == -1:
            return ''

        return self.t_map[key][timestamps[l]][0]



        
        
