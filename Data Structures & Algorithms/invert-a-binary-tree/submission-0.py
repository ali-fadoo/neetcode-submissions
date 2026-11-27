# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None

        root.right, root.left = root.left, root.right
        
        self.invertTree(root.left)
        self.invertTree(root.right)

        return root
        



        #start at the root and keep going down till the end of the tree, invert all the child nodes that are next to each other and the whole thing will be inverted