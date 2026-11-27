class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        s = sorted(list(set(nums)))
        return s != sorted(nums)
        