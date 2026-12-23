class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)

        pre = 1
        i = 0
        while i < len(nums):
            res[i] *= pre
            pre = nums[i] * pre
            i += 1
        pre = 1
        i = len(nums) - 1
        while i >= 0:
            res[i] *= pre
            pre = nums[i] * pre
            i -= 1
        return res
