"""Template for a hand-written class in src/BH. Copy it to the path of its C# name, such as src/BH/oM/DataSchema/Example.py, and edit it.

Nothing else is needed: the path is the C# name, and py2cs finds the assembly and repository in the type index, from the namespace.
"""

from __future__ import annotations

from typing import Annotated

from pydantic import Field

from BH.oM.Base.BHoMObject import BHoMObject
from bhom_schema._support import ClrType, Quantity

# Derive from SchemaModel (from bhom_schema._support) instead when the class has no BHoM base class
class Example(BHoMObject):
    """What this class describes. BHoM requires a description on every oM class."""
    # Text, with a default and a description
    Reference: str = Field("", description="The project reference.")
    # A whole number; ClrType('long') says the C# type is long rather than int (the generator moves it to the type index)
    Count: Annotated[int, ClrType("long")] = Field(0, description="How many there are.")
    # A physical quantity: the C# property gets the [Length] attribute
    Span: Annotated[float, Quantity("Length", "m")] = Field(1.5, description="Distance between the supports.")
    # Optional value: "or nothing"
    Stage: int | None = Field(None, description="The RIBA stage, when known.")
    # A list starts empty for every new object
    Tags: list[str] = Field(default_factory=list, description="Free labels.")
