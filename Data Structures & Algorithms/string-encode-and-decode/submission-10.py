class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for s in strs:
            res.append(f"{len(s)}#{s}")
        
        return ''.join(res)


    def decode(self, s: str) -> List[str]:
        n = len(s)
        cur = 0
        res = []
        while cur < n:
            string_length = 0
            while s[cur].isdigit():
                string_length *= 10
                string_length += int(s[cur])
                cur += 1
            
            cur += 1 # for delim

            res.append(s[cur:cur+string_length])
            cur += string_length
        

        return res


                
