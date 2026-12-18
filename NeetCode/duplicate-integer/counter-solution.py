from collections import Counter

class Solution:
    def hasDuplicate(self, nums: list[int]) -> bool:
        if len(nums) == 0:
            return False
        elif Counter(nums).most_common(1)[0][1] > 1:
            return True
        return False