# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    max_distance = 0

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.assessDepth(root)
        return self.max_distance

    def assessDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            # we are at a terminal node, return -1
            return -1
        else:
            # determine how far each node is from a terminal node
            distance_right = self.assessDepth(root.right) + 1
            distance_left = self.assessDepth(root.left) + 1

            # determine whether the terminal nodes themselves are farther apart from each other than the root
            self.max_distance = max(self.max_distance, distance_right + distance_left)

            # return the max depth of the current node from a terminal node
            print("at node:", root.val)
            print("at depth:", max(distance_right, distance_left))
            print("distance_right:", distance_right)
            print("distance_left:", distance_left)
            print("max_distance:", self.max_distance)
            print()
            return max(distance_right, distance_left)

        #             1

        #             2
        #         3       4
        #     5               6
        # 7                       8

        # 2 knows 7 is 3 away
        # 2 knows 8 is 3 away
        # 2 knows the distance between 7 and 8 is 3+3 = 6
        # 1 knows the distance between itself and the leaf is max 4