class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                l = max(0, i - v)
                r = min(n - 1, i + v)
                diff[l] += 1
                diff[r + 1] -= 1
        ans = 0
        cover = 0
        added_until = -1
        for i in range(n):
            cover += diff[i]
            if cover == 0 and i > added_until:
                ans += 1
                added_until = min(n - 1, i + 2)
        return ans