class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        total = sum(nums)
        left = 0
        mini = float('inf')
        ans = 0
        for i in range(len(nums)):
            left += nums[i]
            a = left // (i + 1)
            b = (total - left) // (len(nums) - i - 1) if i != len(nums) - 1 else 0
            diff = abs(a - b)
            if diff < mini:
                mini = diff
                ans = i
        return ans
