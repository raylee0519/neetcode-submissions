class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:

        def find(root, key):
            if not root:
                return None

            if key < root.val:
                root.left = find(root.left, key)

            elif key > root.val:
                root.right = find(root.right, key)

            else:
                # 자식이 없거나 오른쪽 자식만 존재
                if not root.left:
                    return root.right

                # 왼쪽 자식만 존재
                if not root.right:
                    return root.left

                # 양쪽 자식이 모두 존재
                node = root.right

                while node.left:
                    node = node.left

                root.val = node.val
                root.right = find(root.right, node.val)

            return root

        return find(root, key)