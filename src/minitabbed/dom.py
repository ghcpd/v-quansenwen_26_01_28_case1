from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable, Iterator, Optional, Type, TypeVar


class NoMatches(LookupError):
    pass


class TooManyMatches(LookupError):
    pass


T = TypeVar("T", bound="Node")


@dataclass
class Node:
    id: Optional[str] = None
    children: list[Node] = field(default_factory=list)

    def add_child(self, child: Node) -> None:
        self.children.append(child)

    def walk(self) -> Iterator[Node]:
        for child in self.children:
            yield child
            yield from child.walk()

    def query(self, node_type: Type[T]) -> list[T]:
        return [node for node in self.walk() if isinstance(node, node_type)]

    def query_id(self, node_id: str, *, expect_type: Type[T] | None = None) -> list[Node] | list[T]:
        matches: list[Node] = []
        for node in self.walk():
            if node.id == node_id:
                if expect_type is not None and not isinstance(node, expect_type):
                    continue
                matches.append(node)
        return matches if expect_type is None else matches  # type: ignore[return-value]

    def query_one_id(self, node_id: str, *, expect_type: Type[T] | None = None) -> Node | T:
        matches = self.query_id(node_id, expect_type=expect_type)
        if not matches:
            raise NoMatches(f"No node with id: {node_id}")
        if len(matches) > 1:
            raise TooManyMatches(f"More than one node with id: {node_id}")
        return matches[0]

    def query_one(self, node_type: Type[T]) -> T:
        matches = self.query(node_type)
        if not matches:
            raise NoMatches(f"No matches for type: {node_type.__name__}")
        if len(matches) > 1:
            raise TooManyMatches(f"More than one match for type: {node_type.__name__}")
        return matches[0]

    def get_child_by_type(self, node_type: Type[T]) -> T:
        matches = [child for child in self.children if isinstance(child, node_type)]
        if not matches:
            raise NoMatches(f"No child matches for type: {node_type.__name__}")
        if len(matches) > 1:
            raise TooManyMatches(f"More than one child match for type: {node_type.__name__}")
        return matches[0]

    def get_child_by_id(self, node_id: str, *, expect_type: Type[T] | None = None) -> Node | T:
        for child in self.children:
            if child.id == node_id:
                if expect_type is not None and not isinstance(child, expect_type):
                    raise TypeError(f"Unexpected type: {type(child).__name__}")
                return child if expect_type is None else child
        raise NoMatches(f"No child with id: {node_id}")

    def find_by_id(self, node_id: str, *, expect_type: Type[T] | None = None) -> Node | T:
        for node in self.walk():
            if node.id == node_id:
                if expect_type is not None and not isinstance(node, expect_type):
                    raise TypeError(f"Unexpected type: {type(node).__name__}")
                return node if expect_type is None else node
        raise NoMatches(f"No node with id: {node_id}")


def ensure_iterable(items: Iterable[Node]) -> list[Node]:
    return list(items)
