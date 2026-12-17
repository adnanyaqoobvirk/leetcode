class Solution:
    def missingNumber(self, arr: list[int]) -> int:
        diff = (arr[-1] - arr[0]) // len(arr)
        lo, hi = 0, len(arr) - 1
        while lo < hi:
            mid = lo + (hi - lo) // 2

            if mid * diff + arr[0] == arr[mid]:
                lo = mid + 1
            else:
                hi = mid
        return hi * diff + arr[0]