class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        final = {}
        output = []
        for n in nums:
            final[n] = final.get(n,0) + 1
        klist = []
        for i in range(len(nums)+1):
            klist.append([])

        for keys in final : 
            klist[final[keys]].append(keys) #until here we have the klist that is a list of lists where each index acts as a frequency number
        for i in range(len(klist)-1, 0, -1):
            if not klist[i]: 
                continue 
            else:
                for num in klist[i]:
                    output.append(num)
                    if len(output)== k:
                        return output
        

        

            
