class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        final = {}
        for word in strs:
            counts = [0]*26
            for c in word:
                #ord() -> built in python function that returns the symbols's utf code 'a' - > 97
                index = ord(c) - ord('a')
                counts[index] +=1
            #since counts until here is a list, cannot be used as key for a dict. 
            freq_tuple = tuple(counts)
            if final.get(freq_tuple) is None: 
                final[freq_tuple] = [word]
            else:
                final[freq_tuple].append(word)
        return list(final.values())

        