# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # def dfs(node):
        #     if not node:
        #         return 0
        #     depth = 1
        #     if node.left:
        #         depth += dfs(node.left)
        #     if node.right:
        #         depth = max(depth, 1 + dfs(node.right)) 
        #     return depth
        # return dfs(root)
        # Time: O(n) from visitng all the nodes
        # Space: O(h) from the stack trace
        # if not root:
        #     return 0
        # return max(self.maxDepth(root.left) + 1, self.maxDepth(root.right) + 1)
        # Time: O(n) from visiting all nodes

        if not root:
            return 0
        stack = [(root, 1)]
        maxDepth = 1
        while stack:
            cur, depth = stack.pop()
            maxDepth = max(maxDepth, depth)
            if cur.right:
                stack.append((cur.right, depth + 1))
            if cur.left:
                stack.append((cur.left, depth + 1))
        return maxDepth        
