# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # bfs where base case is if a node doesn't have a child
        if not root:
            return root
        else:
            root.left = self.invertTree(root.left)
            root.right = self.invertTree(root.right)

            temp = root.left
            root.left = root.right
            root.right = temp

        return root