class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        a,j = 0,0
        dict_c = {}
        for i in range(len(nums)):
            dict_c[nums[i]] = i

        for i in range(len(nums)):
            key = target - nums[i]
            if dict_c.get(key) is not None and dict_c.get(key)!=i:
                a = i
                j = dict_c.get(key)
                break
        return [a,j]