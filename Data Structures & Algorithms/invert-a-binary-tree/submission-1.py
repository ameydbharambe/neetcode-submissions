# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:

        #Binary Tree Problems: There is a base case and a recursive case

        #Base Case: Binary Tree is Empty so just return as it is
        if root is None:
            return root

        #Recursive Case: There is left and right node so we swap them using the method so left subtree goes to right and vice versa. If not python, create temp variable to swap. 
        root.right, root.left = self.invertTree(root.left), self.invertTree(root.right)

        return root