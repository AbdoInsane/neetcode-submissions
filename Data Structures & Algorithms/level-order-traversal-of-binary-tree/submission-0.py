# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        curr_li = [root]
        out = []

        while curr_li:
            new_li = []
            out.append(curr_li)
            
            for node in curr_li:
                if not node:
                    continue

                if node.left:
                    new_li.append(node.left)
                if node.right:
                    new_li.append(node.right)
            curr_li = new_li
        
        result = []
        for level in out:
            level_li = []
            for node in level:
                level_li.append(node.val)
            result.append(level_li)
        return result
            
