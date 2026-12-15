# This file is part of the Buildings and Habitats object Model (BHoM)
# Copyright (c) the respective contributors. All rights reserved.
#
# Each contributor holds copyright over their respective contributions.
# The project versioning (Git) records all such contribution source information.
#
#
# The BHoM is free software: you can redistribute it and/or modify
# it under the terms of the GNU Lesser General Public License as published by
# the Free Software Foundation, either version 3.0 of the License, or
# (at your option) any later version.
#
# The BHoM is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU Lesser General Public License for more details.
#
# You should have received a copy of the GNU Lesser General Public License
# along with this code. If not, see <https://www.gnu.org/licenses/lgpl-3.0.html>.
# pyright: reportUnknownVariableType=false, reportIncompatibleVariableOverride=false

from __future__ import annotations

from abc import ABC
from typing import Annotated

from pydantic import Field

from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.DataSchema.Enums.StructuralElementType import StructuralElementType
from bhom_schema._support import DisplayText


class BaseStructuralElement(BHoMObject, ABC):
    """Base class of the structural element types of a building (column, beam, slab, roof and pile foundation): the properties they share."""
    IsRefurbished: Annotated[bool | None, DisplayText('Refurbishment')] = Field(default=None, description='True when the building retains existing structure (refurbishment or retrofit) rather than being wholly new-build; false when no existing structure is retained. Derivation: Current code: true when more than 10% of all elements have a Phase Demolished value other than none. Edge cases: Retained frames with no modelled demolition currently read as false; 63NBS is the only true value in the dataset. Same value on every subclass for now. Aliases: retrofit, refurb, existing building reuse, retained structure.')
    TypicalSize: Annotated[str | None, DisplayText('Typical size')] = Field(default=None, description='The Revit type name of the representative member of this element type, e.g. a section designation or slab description. Derivation: Column: most frequent type name among columns of the typical material. Beam: type with the most plan length, among types at or above the 25th length-weighted percentile of section size (ignores secondary members) and excluding non-floor names (lintel, balustrade, ground beam etc.). Slab: type name with the largest area on suspended floors, excluding ground-bearing types. Aliases: section size, member size, type name.')
    TypicalType: Annotated[StructuralElementType | None, DisplayText('Typical type')] = Field(default=None, description='The predominant system or type for this element. Null for N/A or Unknown, and for Column and Beam. Slab and Roof use the slab types; PileFoundation uses the foundation types (and covers all foundation types, piled or not). Derivation: Slab: type of the type name with the largest area on suspended floors. Roof: the same, at or above the roof level. PileFoundation: keyword rules for piles (excluding pile caps), raft, vibro and stone, then the dominant pile or foundation material. Edge cases: Slab type comes from the single largest type name, not the largest total area per type. PileFoundation also holds non-piled foundations (pads, rafts). Some piled foundations are not drawn as 3D objects and are therefore not counted. Aliases: slab type, floor type, roof type, foundation type.')
