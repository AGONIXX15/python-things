from typing import TypeVar, Generic, Optional

T = TypeVar('T')


class BinaryTree:
    def __init__(self, arr: list[T]):
        self.__arr: Optional[list[T]] = None if arr is None else arr

    def right(self, index: int) -> int:
        return index*2+2

    def left(self, index: int) -> int:
        return index*2+1

    def parent(self, index: int) -> int:
        return (index-1)//2


    def insert(self, value: int) -> int:
        ...
