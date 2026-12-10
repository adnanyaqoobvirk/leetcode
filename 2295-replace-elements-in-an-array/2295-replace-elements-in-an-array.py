class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        num_idx_map = {num: i for i, num in enumerate(nums)}
        for src, dst in operations:
            i = num_idx_map[src]
            nums[i] = dst
            num_idx_map[dst] = i
            del num_idx_map[src]
        return nums