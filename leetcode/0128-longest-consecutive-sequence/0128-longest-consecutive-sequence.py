class Solution(object):
    def longestConsecutive(self, nums):
        num_set = set(nums)
        longest_length = 0

        for num in num_set:
            if num - 1 not in num_set:
                count = 1
                current = num

                while current + 1 in num_set:
                    count += 1
                    current += 1

                longest_length = max(longest_length, count)

        return longest_length
        