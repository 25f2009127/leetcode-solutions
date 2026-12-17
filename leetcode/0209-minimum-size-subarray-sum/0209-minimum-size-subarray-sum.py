class Solution(object):
    def minSubArrayLen(self, target, nums):
        left =0
        right =0
        current_sum = 0
        smallest_length = float('inf')
        while right < len(nums):
            current_sum += nums[right]
            while current_sum >= target:
                length = right - left + 1
                smallest_length= min(smallest_length,length)
                current_sum -= nums[left]
                left += 1
            right += 1
        if smallest_length == float('inf'):
            return 0
        else:
            return smallest_length
        """
        :type target: int
        :type nums: List[int]
        :rtype: int
        """
        