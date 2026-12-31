# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def maxDepth(self, root: Optional[TreeNode]) -> int:
        leftCount = 0
        rightCount = 0
        count = 0


        if root is None:
            return 0
        if root.left is not None:
            leftCount = leftCount + self.maxDepth(root.left)
            print(leftCount)
        if root.right is not None:
            rightCount = rightCount + self.maxDepth(root.right)
            print(rightCount)
        count = 1+count+max(leftCount, rightCount)
        return count

        