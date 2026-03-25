# unionfind

A small Python package that provides a reusable union-find (disjoint-set) data structure.

## Install

Install from the local project path:

```bash
pip install /Users/ruben/Development/unionfind
```

For active development across projects, install in editable mode:

```bash
pip install -e /Users/ruben/Development/unionfind
```

## Usage

```python
from unionfind import UnionFind

uf = UnionFind([1, 2, 3, 4])
uf.union(1, 2)
uf.union(3, 4)

assert uf.connected(1, 2)
assert not uf.connected(1, 3)
assert uf.size(1) == 2
assert uf.components == 2
```

## API

- `UnionFind(items=())`: create a union-find with optional initial items
- `add(item)`: add a new singleton item
- `find(item)`: get the representative for an item
- `union(a, b)`: merge two sets
- `connected(a, b)`: check whether two items are in the same set
- `size(item)`: get the size of the item’s set
- `groups()`: get all current disjoint sets
- `components`: number of current sets
