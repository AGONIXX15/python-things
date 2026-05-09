from typing import Optional


root: list[Optional[int]] = [-10, 9, 20, None, None, 15, 7]


def preorder(root: list[Optional[int]], index: int) -> None:
    if index >= len(root) or root[index] is None:
        return
    print(root[index], end=" ")
    preorder(root, index*2+1)
    preorder(root, index*2+2)


def inorder(root: list[Optional[int]], index: int) -> None:
    if index >= len(root) or root[index] is None:
        return
    inorder(root, index*2+1)
    print(root[index], end=" ")
    inorder(root, index*2+2)


preorder(root, 0)
print()
inorder(root, 0)
print()
