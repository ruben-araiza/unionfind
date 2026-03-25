from __future__ import annotations

from collections import defaultdict
from collections.abc import Hashable, Iterable
from typing import Generic, TypeVar

T = TypeVar("T", bound=Hashable)

__all__ = ["UnionFind"]


class UnionFind(Generic[T]):
    """Disjoint-set data structure with path compression and union by size."""

    def __init__(self, items: Iterable[T] = ()) -> None:
        self._parent: dict[T, T] = {}
        self._size: dict[T, int] = {}
        self._components = 0

        for item in items:
            self.add(item)

    def __contains__(self, item: T) -> bool:
        return item in self._parent

    def __len__(self) -> int:
        return len(self._parent)

    @property
    def components(self) -> int:
        return self._components

    def add(self, item: T) -> bool:
        """Add an item as its own singleton set."""
        if item in self._parent:
            return False

        self._parent[item] = item
        self._size[item] = 1
        self._components += 1
        return True

    def find(self, item: T) -> T:
        """Return the representative item for the set containing ``item``."""
        if item not in self._parent:
            raise KeyError(item)

        parent = self._parent[item]
        if parent != item:
            self._parent[item] = self.find(parent)
        return self._parent[item]

    def union(self, left: T, right: T) -> T:
        """Merge the sets containing ``left`` and ``right`` and return the root."""
        if left not in self._parent:
            self.add(left)
        if right not in self._parent:
            self.add(right)

        left_root = self.find(left)
        right_root = self.find(right)

        if left_root == right_root:
            return left_root

        if self._size[left_root] < self._size[right_root]:
            left_root, right_root = right_root, left_root

        self._parent[right_root] = left_root
        self._size[left_root] += self._size[right_root]
        del self._size[right_root]
        self._components -= 1
        return left_root

    def connected(self, left: T, right: T) -> bool:
        """Return whether two items are in the same set."""
        return self.find(left) == self.find(right)

    def size(self, item: T) -> int:
        """Return the size of the set containing ``item``."""
        return self._size[self.find(item)]

    def groups(self) -> list[set[T]]:
        """Return all current disjoint sets."""
        grouped: dict[T, set[T]] = defaultdict(set)
        for item in self._parent:
            grouped[self.find(item)].add(item)
        return list(grouped.values())
