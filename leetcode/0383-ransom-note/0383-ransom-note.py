class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        dic1={}
        dic2={}
        for char in ransomNote:
            if char in dic1:
                dic1[char]+=1
            else:
                dic1[char]=1
        for char in magazine:
            if char in dic2:
                dic2[char]+=1
            else:
                dic2[char]=1

        for char in dic1:
            if dic2.get(char,0) < dic1[char]:
                return False
            
        return True
        """
        :type ransomNote: str
        :type magazine: str
        :rtype: bool
        """
        