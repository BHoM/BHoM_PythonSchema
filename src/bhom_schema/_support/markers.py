"""Plain metadata markers used inside ``typing.Annotated``. Pydantic ignores them at runtime."""

from __future__ import annotations
from dataclasses import dataclass


@dataclass(frozen=True)
class ClrType:
    """The C# type the type index records for a field, as the table helpers carry it in the field's metadata (`field_markers`); never written in a class file."""
    name: str


@dataclass(frozen=True)
class Quantity:
    """The physical quantity (for example ``Length``) and SI unit (for example ``m``) of a field."""
    category: str
    unit: str


@dataclass(frozen=True)
class DisplayText:
    """The C# ``DisplayText`` attribute of a field."""
    text: str


@dataclass(frozen=True)
class DynamicProperty:
    """Marks a field that is a C# ``DynamicProperty``."""
    pass
