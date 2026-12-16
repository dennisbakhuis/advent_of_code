"""Class to keep track of groups that get merged (union-find)."""

from __future__ import annotations

from collections.abc import Hashable, Iterable


class DisjointSet[T: Hashable]:
    """
    Groups of items that can be merged, also known as union-find.

    Every group has one representative item. Merging two groups only points one
    representative to the other, which makes it much faster than merging sets when
    connecting thousands of things one by one (closest junction boxes, network cables).
    Items are added automatically the first time they are used.
    """

    def __init__(self, items: Iterable[T] = ()) -> None:
        """
        Start with every item in a group of its own.

        Parameters
        ----------
        items : Iterable[T], optional
            The items to start with, by default none.
        """
        self._parent: dict[T, T] = {item: item for item in items}
        self._size: dict[T, int] = dict.fromkeys(self._parent, 1)

    def find(self, item: T) -> T:
        """Return the representative of the group holding the item."""
        parent = self._parent
        if item not in parent:
            parent[item] = item
            self._size[item] = 1
            return item

        root = item
        while parent[root] != root:
            root = parent[root]

        # Point everything on the way directly to the root, so the next find is instant.
        while parent[item] != root:
            parent[item], item = root, parent[item]

        return root

    def union(self, first: T, second: T) -> bool:
        """
        Merge the groups of two items.

        The smaller group is attached to the larger one, which keeps the trees flat.

        Returns
        -------
        bool
            True if two groups were merged, False if the items were already together.
        """
        first, second = self.find(first), self.find(second)
        if first == second:
            return False

        if self._size[first] < self._size[second]:
            first, second = second, first
        self._parent[second] = first
        self._size[first] += self._size.pop(second)

        return True

    def connected(self, first: T, second: T) -> bool:
        """Return whether two items are in the same group."""
        return self.find(first) == self.find(second)

    def size(self, item: T) -> int:
        """Return the size of the group holding the item."""
        return self._size[self.find(item)]

    def sizes(self) -> list[int]:
        """Return the size of every group, largest first."""
        return sorted(self._size.values(), reverse=True)

    def groups(self) -> list[set[T]]:
        """Return all groups as sets."""
        result: dict[T, set[T]] = {}
        for item in self._parent:
            result.setdefault(self.find(item), set()).add(item)

        return list(result.values())

    def __len__(self) -> int:
        """Return the number of groups."""
        return len(self._size)
