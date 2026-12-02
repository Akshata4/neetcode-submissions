class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hm = {}

        for idx, val in enumerate(nums):
            if (target - val) in hm.keys():
                return [hm[target - val], idx]

            hm[val] = idx