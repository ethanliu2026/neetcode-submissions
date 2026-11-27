class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = dict()
        for i in range(len(nums)):
            d[nums[i]] = i
        for i in range(len(nums)):
            a = target - nums[i]
            if a in d and d[a] != i:
                return [i, d[a]]
        return []