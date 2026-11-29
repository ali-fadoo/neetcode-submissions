# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        if not root:
            return False
        if self.isSameTree(root,subRoot):
            return True
        else:
            return self.isSubtree(root.right,subRoot) or self.isSubtree(root.left,subRoot)

        return isSameTree(root, subRoot)
   
    def isSameTree(self,p,q):
        if not p and not q:
            return True
        if not p or not q:
            return False
        if p.val == q.val:
            return self.isSameTree(p.right,q.right) and self.isSameTree(p.left,q.left)
        return False

        


        

        




        

        #basically just go through the tree with root and compare each node to the subroots root if they r equal then compare the lefts and the rights and if they are equal then good if not then return false, but how would we compare with the same length