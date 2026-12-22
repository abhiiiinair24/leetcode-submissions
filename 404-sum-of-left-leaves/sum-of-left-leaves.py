# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumOfLeftLeaves(self, root: TreeNode | None) -> int:
        
        def traversal(root, is_left):
            
            #Base case
            if root is None:
                return 0
            
            if is_left and root.left is  None and root.right is  None:
                return root.val
            
            left_sum = traversal(root.left, True)
            right_sum = traversal(root.right,False)

            return left_sum + right_sum
        
        return traversal(root,False)



        

