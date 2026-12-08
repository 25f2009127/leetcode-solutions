class Solution(object):
    def isAnagram(self, s, t):
        dic1={}
        dic2={}
        for char in s:
            if char in dic1:
                dic1[char]+=1
            else:
                dic1[char]=1
        for char in t:
            if char in dic2:
                dic2[char]+=1
            else:
                dic2[char]=1
        if dic1 == dic2:
            return True
        else:
            return False


        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        