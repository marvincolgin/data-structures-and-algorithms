"""Types shared by the sorts."""

from __future__ import annotations

from typing import Any, Protocol, TypeVar


class SupportsLessThan(Protocol):
    """Anything that can be ordered with ``<``."""

    def __lt__(self, other: Any, /) -> bool: ...


T = TypeVar("T", bound=SupportsLessThan)


def require_items(arr: list[Any]) -> None:
    """Raise ValueError for an empty list, as the 2019 sorts did."""
    if not arr:
        raise ValueError("No Elements")
