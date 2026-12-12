class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max_val, sec_max_val = -inf, -inf
        for num in nums:
            num = abs(num)
            if num > max_val:
                sec_max_val = max_val
                max_val = num
            elif num > sec_max_val:
                sec_max_val = num
        return max_val * sec_max_val * 10**5