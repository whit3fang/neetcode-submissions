class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []

        for s in strs:
            n = len(s)
            res.extend([str(n), '#', s])
        
        print('encode', res)
        return "".join(res)

    def decode(self, s: str) -> List[str]:
        i, n = 0, len(s)
        res = []
        
        while i < n:
            j = i
            num = ""
            while s[j] != '#':
                num += s[j]
                j += 1
            
            l = int(num)

            res.append(s[j+1 : j + l + 1])
            i = j + 1 + l
        
        return res
                

                
