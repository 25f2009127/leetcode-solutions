class Solution(object):
    def subarraySum(self, nums, k):
        current_sum = 0
        dic = {0: 1}
        count = 0

        for i in nums:
            current_sum += i

            count += dic.get(current_sum - k, 0)

            dic[current_sum] = dic.get(current_sum, 0) + 1

        return count
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        