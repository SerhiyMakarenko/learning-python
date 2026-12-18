from collections import Counter

class Solution:
    def hasDuplicate(self, nums: list[int]) -> bool:
        return len(Counter(nums)) < len(nums)