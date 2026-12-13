class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """

        def shift(c,x):
            return chr(ord(c) + x)
        chars = list(s)
        
        for i in range(1,len(s),2):    
            chars[i] = shift(s[i-1], int(s[i]))
        return "".join(chars)
        