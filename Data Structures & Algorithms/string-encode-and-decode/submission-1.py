class Solution:

    def encode(self, strs: List[str]) -> str:
        final = ""
        for s in strs:
            n = len(s)
            final+= str(n)+"#"+s
        return final


    def decode(self, s: str) -> List[str]:
        pointer = 0
        output = []
        while(pointer<len(s)):
            j = pointer
            while(s[j]!='#'):
                j+=1
            n = int(s[pointer:j])
            start = j + 1
            stop = start + n
            word = s[start:stop]
            output.append(word)
            pointer = stop
        return output



