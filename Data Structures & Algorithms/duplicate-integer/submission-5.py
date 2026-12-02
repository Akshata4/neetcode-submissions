class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        has = {}

        for i in nums:
            if has.get(i):
                return True
            has[i] = 1
        return False