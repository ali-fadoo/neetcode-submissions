class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        start = 0
        end = len(numbers) - 1
        while start < end:
            if numbers[start] + numbers[end] == target:
                return [start + 1, end + 1]
            elif numbers[start] + numbers[end] > target:
                end = end - 1
            else:
                start = start + 1
            





        #make use 2 pointers, one at the first element and one at the last, add them if they equal to target then good, if its too bog then move the right element left
        