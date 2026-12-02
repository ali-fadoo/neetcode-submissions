# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []                   #base case
        
        result = []                     #final list to return
        queue = deque([root])           #queue with root node

        while queue:                    
            level = []                  #tracks every level then is added into the result
            level_size = len(queue)     #length of the queue

            for x in range(level_size):
                node = queue.popleft()
                level.append(node.val)

                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

            result.append(level)

        return result







        #check if the binary tree exists, return null if not
        #from the root, go one level deeper and return all the values, and keep repeating until the tree is done (use a queue)

        