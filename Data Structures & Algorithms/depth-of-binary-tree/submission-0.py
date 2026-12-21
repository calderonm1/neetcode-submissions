# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        return self.dfsCounter(root)


    def dfsCounter(self, root: Optional[TreeNode], depthCount = 0) -> int:
        # dfs and pass an integer in being the current depth count
        if root:
            depthCount = max(self.dfsCounter(root.left, depthCount), self.dfsCounter(root.right, depthCount)) + 1
        return depthCount

        