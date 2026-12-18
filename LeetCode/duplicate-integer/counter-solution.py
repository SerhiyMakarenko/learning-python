from collections import Counter

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        if Counter(nums).most_common(1)[0][1] > 1:
            return True
        return False