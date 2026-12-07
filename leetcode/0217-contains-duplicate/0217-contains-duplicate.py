class Solution(object):
    def containsDuplicate(self, nums):
        num = set()
        for i in range(len(nums)):
            if nums[i] in num:
                return True
            else:
                num.add(nums[i])
        return False
        """
        :type nums: List[int]
        :rtype: bool
        """
        