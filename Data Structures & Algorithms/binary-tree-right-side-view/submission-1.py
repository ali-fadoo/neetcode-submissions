# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        
        if not root:
            return []

        result = []
        queue = deque([root])

        while queue:
            level = []
            level_size = len(queue)

            for x in range (level_size):

                node = queue.popleft()          # pop node from the queue 
                level.append(node.val)          # add node to the level 

                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)


            result.append(level[-1])    # add the last node in the level to the result

        return result 
