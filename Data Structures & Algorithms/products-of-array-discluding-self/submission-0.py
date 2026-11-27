class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total = calculateTotal(nums)
        L = []
        for i in range(len(nums)):
            if nums[i] == 0:
                L.append(calculateTotal(nums[:i] + nums[i+1:]))
            else:
                L.append(total//nums[i])
        return L

def calculateTotal(nums):
    total = 1
    for i in range(len(nums)):
        total *= nums[i]
    return total