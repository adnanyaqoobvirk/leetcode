class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        ans, n = 0, len(nums)
        for i in range(n):
            minimum = maximum = nums[i]
            for j in range(i + 1, n):
                minimum = min(minimum, nums[j])
                maximum = max(maximum, nums[j])
                ans += maximum - minimum
        return ans