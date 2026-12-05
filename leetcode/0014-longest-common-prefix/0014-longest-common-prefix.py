class Solution(object):
    def longestCommonPrefix(self, strs):
        n = ''
        for i in range(len(strs[0])):
            char = strs[0][i]
            for word in strs:
                if i >= len(word) or char != word[i]:
                    return n
            n += char
            
        return n 



        """
        :type strs: List[str]
        :rtype: str
        """
        