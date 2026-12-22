class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        dic = {}
        freq = [0] * len(s)
        i = 0
        for char in s:
            num = dic.get(char)
            if(num == 0 or num):
                freq[num] += 1
            else:
                dic[char] = i
                freq[i] = 1
                i += 1
        if k >= len(s):
            return 0
        freq.sort()
        output = 0
        for i in range(0, len(s) - k):
            output += freq[i]
        return output