# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def widthOfBinaryTree(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        max_width = 0
        q = deque([(root, 0)])
        
        while q:
            size = len(q)
            first_idx = q[0][1]
            
            for i in range(size):
                node, idx = q.popleft()
                idx -= first_idx
                
                if i == size - 1:
                    max_width = max(max_width, idx + 1)
                if node.left:
                    q.append((node.left, 2 * idx))
                if node.right:
                    q.append((node.right, 2 * idx + 1))
        return max_width