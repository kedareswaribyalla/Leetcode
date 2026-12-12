class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        pos = {v: i for i, v in enumerate(inorder)}
        self.idx = len(postorder) - 1
        def build(left, right):
            if left > right:
                return None
            root_val = postorder[self.idx]
            self.idx -= 1
            root = TreeNode(root_val)
            mid = pos[root_val]
            root.right = build(mid + 1, right)
            root.left = build(left, mid - 1)
            return root
        return build(0, len(inorder) - 1)
