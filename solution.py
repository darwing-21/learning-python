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
        s = list(s)
        for i in range(len(t)):
            find = False
            for j in range(len(s)):
                if t[i] == s[j]:
                    s.pop(j)
                    find = True
                    break
            if not find:
                return t[i]
        