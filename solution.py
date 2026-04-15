class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """
        res = ""
        i, j = 0, 0
        while i < len(word1) and j < len(word2):
            res += word1[i] + word2[j]
            j += 1
            i += 1
        if len(word1) < len(word2):
            res += word2[j:]
        else:
            res += word1[i:]
        return res

    def findTheDifference(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: str
        """
        res = t[len(t) - 1]
        i, j = 0, 0
        while i < len(t) and j < len(s):
            if t[i] == s[j]:
                i += 1
                j = 0
            elif i == len(t) - 1:
                res = t[i]
                break
            else:
                j += 1
        return res 