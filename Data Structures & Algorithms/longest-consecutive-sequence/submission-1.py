class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums) #turning the list of int into hashset since an element lookup is O(1)
        longestseq = 0
        for n in numset:
            if n-1 in numset:
                continue
            curr = n 
            length = 0
            while(curr in numset):
                length+=1
                curr+=1
            longestseq = max(longestseq,length)
        
        return longestseq