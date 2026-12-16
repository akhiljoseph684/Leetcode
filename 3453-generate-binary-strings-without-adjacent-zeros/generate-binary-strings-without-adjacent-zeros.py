class Solution(object):
    def validStrings(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        arr = []
        def traversal(s):
            if len(s) == n:
                arr.append(s)
                return
            traversal(s + "1")
            if not s or s[-1] != "0":
                traversal(s + "0")
        traversal("")
        return arr