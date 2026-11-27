class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            remain = nums[i+1:]
            a = target - nums[i]
            if a in remain:
                indexA = remain.index(a) + i + 1
                return sorted([i, indexA])