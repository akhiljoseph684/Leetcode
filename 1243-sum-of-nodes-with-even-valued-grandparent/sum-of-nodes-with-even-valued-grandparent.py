# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def sumEvenGrandparent(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        def traversal(grand_parent, parent, child):
            if not child:
                return 0
            total_sum = 0
            if(grand_parent and grand_parent.val % 2 == 0):
                total_sum  = child.val
            return total_sum + traversal(parent, child, child.left) + traversal(parent, child, child.right)
        return traversal(None, None, root) 