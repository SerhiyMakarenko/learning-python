from collections import Counter

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        return len(Counter(nums)) < len(nums)