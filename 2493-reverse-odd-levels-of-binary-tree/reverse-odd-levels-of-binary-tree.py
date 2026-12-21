# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def reverseOddLevels(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: Optional[TreeNode]
        """
        def traversal(left, right, i):
            if not left or not right:
                return
            
            if i % 2 == 0:
                left.val, right.val = right.val, left.val

            traversal(left.left, right.right, i + 1)
            traversal(left.right, right.left, i + 1)
        traversal(root.left, root.right, 2)
        return root