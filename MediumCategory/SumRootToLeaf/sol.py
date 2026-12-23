# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        
        #basically dfs
        def dfs(node, current):
            if not node:
                return 0
            #get da root to leaf by simply multiplying it by 10 and add to current
            print(current)
            current = current * 10 + node.val

            #root most
            if not node.left and not node.right:
                return current
            
            #iterate on remaining
            return dfs(node.left, current) + dfs(node.right, current)

        return dfs(root, 0)
