class Solution(object):
    def intersection(self, nums1, nums2):
        unique=[]
        for i in range(len(nums1)):
            for j in range(len(nums2)):
                if nums1[i] == nums2[j] and nums1[i] not in unique:
                    unique.append(nums1[i])
        return unique
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        