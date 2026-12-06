class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        s = {}
        for i, num in enumerate(nums):
            cm = target - num

            if cm in s:
                return [s[cm], i]
            
            s[num] = i