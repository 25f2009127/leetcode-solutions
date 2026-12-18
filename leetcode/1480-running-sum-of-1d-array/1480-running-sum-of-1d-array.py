class Solution(object):
    def runningSum(self, nums):
        prefix = []
        total = 0
        for i in range(len(nums)):
            total += nums[i]
            prefix.append(total)
        return prefix
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        