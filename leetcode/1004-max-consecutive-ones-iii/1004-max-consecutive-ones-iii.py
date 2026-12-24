class Solution(object):
    def longestOnes(self, nums, k):
        left = 0
        right = 0
        zero_count = 0
        max_count = 0
        while right < len(nums):
            if nums[right]==0:
                zero_count += 1
            right += 1
            while zero_count > k:
                if nums[left] == 0:
                    zero_count -= 1
                left += 1
            max_count = max(max_count,right - left)
        return max_count

                    

        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        