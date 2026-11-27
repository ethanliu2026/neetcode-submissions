class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = dict()
        for i in range(len(nums)):
            d[nums[i]] = d.get(nums[i], 0) + 1
        n = []
        c = 0
        while len(n) < k:
            top = max(d, key=d.get)
            n.append(top)
            d[top] = 0
        return n