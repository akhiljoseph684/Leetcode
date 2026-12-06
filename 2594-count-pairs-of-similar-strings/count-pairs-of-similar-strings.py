class Solution(object):
    def similarPairs(self, words):
        """
        :type words: List[str]
        :rtype: int
        """
        num = 0
        for i in range(0, len(words)):
            for j in range(i, len(words)):
                check = True
                freq = {}
                if i != j:
                    for k in words[i]:
                        if k not in words[j]:
                            check = False
                            break
                    for k in words[j]:
                        if k not in words[i]:
                            check = False
                            break
                    if check:
                        num += 1
        return num