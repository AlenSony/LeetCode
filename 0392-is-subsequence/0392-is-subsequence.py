class Solution(object):
    def isSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """

        string = list(s)
        i= 0
        for c in t:
            if i < len(s) and c == string[i]:
                i+=1
            
        return i == len(s)

        