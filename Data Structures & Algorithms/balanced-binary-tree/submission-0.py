# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    IsBalanced = True

    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.getSubtreeHeight(root)
        return self.IsBalanced

    def getSubtreeHeight(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        
        subtreeHeight_left = self.getSubtreeHeight(root.left)
        subtreeHeight_right = self.getSubtreeHeight(root.right)

        if abs(subtreeHeight_right - subtreeHeight_left) > 1:
            self.IsBalanced = False

        return max(subtreeHeight_left, subtreeHeight_right) + 1