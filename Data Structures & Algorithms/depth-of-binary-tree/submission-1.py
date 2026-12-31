# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def maxDepth(self, root: Optional[TreeNode]) -> int:
        #Define 3 variables: leftCount, rightCount, count
        leftCount = 0 #for each small binary tree count the left nodes
        rightCount = 0 #for each small binary tree count the right nodes
        count = 0 #maintain total counts of nodes so if left nodes give larger depth for a subtree
        #use that but if right nodes give larger depth add that length


        if root is None:
            return 0

        #Maintain count of left nodes for each subtree
        if root.left is not None:
            leftCount = leftCount + self.maxDepth(root.left)
            print(leftCount)
        #Maintain count of right nodes for each subtree
        if root.right is not None:
            rightCount = rightCount + self.maxDepth(root.right)
            print(rightCount)
        
        #After finding out if left nodes or right nodes give larger depth, add that to maxdepth
        count = 1+count+max(leftCount, rightCount)
        return count

        