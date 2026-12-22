class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hm = {}

        for i in nums:
            hm[i] = hm.get(i, 0) + 1
        
        sorted_key = sorted(hm, key=hm.get, reverse=True)
        return sorted_key[:k]