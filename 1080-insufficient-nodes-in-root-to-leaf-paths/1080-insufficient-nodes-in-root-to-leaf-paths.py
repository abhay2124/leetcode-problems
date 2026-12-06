from typing import Optional

class Solution:
    def sufficientSubset(self, root: Optional[TreeNode], limit: int) -> Optional[TreeNode]:
        def dfs(node, acc):
            if not node:
                return None
            acc += node.val
            if not node.left and not node.right:
                return node if acc >= limit else None
            node.left = dfs(node.left, acc)
            node.right = dfs(node.right, acc)
            return node if (node.left or node.right) else None

        return dfs(root, 0)