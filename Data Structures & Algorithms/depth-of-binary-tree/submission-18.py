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
        q = deque([root])        
        level = 0
        while q:
            for i in range(len(q)):
                cur = q.popleft()
                if not cur:
                    return level
                if cur.left:
                    q.append(cur.left)
                if cur.right:
                    q.append(cur.right)
            level += 1
        return level

            