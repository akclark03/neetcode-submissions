# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        def count_children(count, curr):
            lc, rc = count, count
            if curr.left:
                lc = count_children(count + 1, curr.left)
            if curr.right:
                rc = count_children(count + 1, curr.right)
            return lc if lc >= rc else rc
        return count_children(1, root) if root else 0