class Solution:

    def encode(self, strs: List[str]) -> str:
        #o = []
        r = ""
        #print('encode', len(strs))
        for s in strs:
            #o.append(f"{len(s)}#{s}")
            r += f"{len(s)}#{s}"
        return r
        #return "".join(o)

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        n = len(s)
        #print(f"s -> {s}")
        while i < n:
            count = 0
            while s[i].isdigit():
                count = count*10 + int(s[i])
                i += 1
                
            
          
            i += 1
            res.append(s[i: i + count])
            i += count
        
        #print(len(res))
        return res

                
