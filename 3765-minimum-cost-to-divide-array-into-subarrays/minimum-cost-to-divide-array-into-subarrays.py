class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        p = [0] * (n + 1)
        c = [0] * (n + 1)
        for i in range(n):
            p[i + 1] = p[i] + nums[i]
            c[i + 1] = c[i] + cost[i]
        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        for i in range(1, n + 1):
            for j in range(i):
                curr = dp[j] + p[i] * (c[i] - c[j]) - k * c[j] + k * c[n]
                dp[i] = min(dp[i], curr)
        return dp[n]
