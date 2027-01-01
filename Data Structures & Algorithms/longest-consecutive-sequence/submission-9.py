class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        best, length = 0, 0
        all = set(nums)

        for val in all:
            if (val - 1) not in all:
                length = 1
                while (val + length) in all:
                    length = length + 1
                best = max(best, length)
        return best

