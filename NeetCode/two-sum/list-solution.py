class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_recorded = {}
        for index, num in enumerate(nums):
            x_num = target - num
            if x_num in nums_recorded:
                return [nums_recorded[x_num], index]
            else:
                nums_recorded[num] = index
