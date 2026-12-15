"""The type index of the stand-in classes of a test module, which need no generated output.

A stand-in names its C# type the way a generated class does, by a module path under `BH.`, and what the generator writes to the index (kind, interfaces,
renamed members, field C# types) is given to `named`. `Registry.installed` makes that the type index for the length of a test.
"""

from __future__ import annotations

import types
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from typing import Any
from unittest import mock

import bhom_schema._support.polymorphic as polymorphic
import bhom_schema._support.type_info as type_info_module
from bhom_schema._support.type_info import Index, integer_check, type_info

def clear_caches() -> None:
    """Clears every cache that depends on the type index."""
    type_info.cache_clear()
    integer_check.cache_clear()
    polymorphic.registered_classes.cache_clear()
    polymorphic._implementers_by_interface.cache_clear()  # pyright: ignore[reportPrivateUsage]

class Registry:
    """The stand-in classes of one test module, with the type index entries they stand for."""

    def __init__(self, assembly: str = "Test_oM", repo: str | None = None) -> None:
        """Starts an empty registry whose classes belong to the given assembly and repository."""
        self.assembly = assembly
        self.repo = repo
        self.types: dict[str, tuple[str, tuple[str, ...]]] = {}
        self.details: dict[str, dict[str, Any]] = {}

    def named[T: type](self, clr: str, kind: str = "class", ancestors: tuple[str, ...] = (), **details: Any) -> Callable[[T], T]:
        """Returns a decorator that gives a class the module path of its C# name and records its kind, ancestors and details (`fields`, `renamed_members`) for the index."""
        def decorate(cls: T) -> T:
            """Moves the class to the module of its C# name, and records it."""
            cls.__module__ = clr
            self.types[clr] = (kind, ancestors)
            if details:
                self.details[clr] = details

            return cls

        return decorate

    @contextmanager
    def installed(self, layered: bool = True) -> Iterator[None]:
        """Makes the registry the type index, on top of the committed one when `layered`, until the block ends, and clears the caches on both sides."""
        found = Index()
        if layered:
            real = type_info_module.index()
            found = Index(dict(real.assembly_by_type), dict(real.kind_by_type), dict(real.ancestors_by_type), dict(real.details_by_type), dict(real.repo_by_assembly))

        found.add(self.assembly, types.SimpleNamespace(REPO=self.repo, TYPES=self.types, DETAILS=self.details))
        with mock.patch.object(type_info_module, "index", lambda: found), mock.patch.object(polymorphic, "index", lambda: found):
            clear_caches()
            yield

        clear_caches()
