# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:


        def child_swap(curr):
            if curr.left != None or curr.right != None:
                tmp = curr.left
                curr.left = curr.right
                curr.right = tmp
                if curr.left:
                    child_swap(curr.left)
                if curr.right:
                    child_swap(curr.right)
            return curr

        return child_swap(root) if root else root
    