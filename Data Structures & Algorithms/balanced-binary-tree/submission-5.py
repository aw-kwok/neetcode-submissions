# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def balanced_height(root):
            if not root:
                return (True, 1)

            left_balanced, left_height = balanced_height(root.left)
            right_balanced, right_height = balanced_height(root.right)

            return (left_balanced and right_balanced and abs(left_height - right_height) <= 1, max(left_height, right_height) + 1)
        
        return balanced_height(root)[0]
        
        