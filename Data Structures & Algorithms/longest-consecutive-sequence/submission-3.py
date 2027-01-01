class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        list = set(nums)
        longest = 0
        for num in list:
            if (num - 1) not in list:
                length = 1
                while (num + length) in list:
                    length = length + 1
                longest = max(length, longest)
        return longest

