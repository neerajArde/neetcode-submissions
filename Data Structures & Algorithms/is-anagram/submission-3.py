class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t) :
            return False
        dict_a = {}
        dict_b = {}
        for char in s:
            if char not in dict_a:
                dict_a[char] = 1
            else :
                dict_a[char]+=1 
        for char in t:
            if char not in dict_b:
                dict_b[char] = 1
            else :
                dict_b[char]+=1 
            
        return dict_a == dict_b
            
        