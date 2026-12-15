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

from typing import Annotated

from pydantic import Field

from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Structure.MaterialFragments.IMaterialFragment import IMaterialFragment
from BH.oM.Structure.SurfaceProperties.ISurfaceProperty import ISurfaceProperty
from BH.oM.Structure.SurfaceProperties.PanelDirection import PanelDirection
from BH.oM.Structure.SurfaceProperties.PanelType import PanelType as Structure_oM_PanelType
from bhom_schema._support import Polymorphic, Quantity


class BuiltUpDoubleRibbed(BHoMObject, ISurfaceProperty):
    """Property for 2D analytical elements, made up of one slab supported by double parallel ribs running in one direction beneath them. Ribs and slab can all be made up of different materials."""
    Name: str | None = Field(default=None, description='A unique Name is required for some structural packages to create and identify the object.')
    TopThickness: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='The thickness of the slab sitting on top of the ribs.')
    RibThickness: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Width of each rib.')
    RibHeight: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Height of the ribs, equal to the distance between the bottom of the slab and bottom of the ribs.')
    RibSpacing: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Centre-centre distance between the centre of the double ribs. Measured perpendicular to the rib direction.')
    RibInnerSpacing: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Distance between the double ribs, measured from the side of one to the side of the other. Measured perpendicular to the rib direction.')
    Material: Polymorphic[IMaterialFragment] | None = Field(default=None, description='Structural material of the top slab. If no material is provided for the ribs then this material is used for them as well.')
    RibMaterial: Polymorphic[IMaterialFragment] | None = Field(default=None, description='Structural material of the ribs. If nothing is provided, the Material will be used instead.')
    Direction: PanelDirection = Field(default=PanelDirection.X, description='Specifies if the ribs are running in local x or y direction.')
    PanelType: Structure_oM_PanelType = Field(default=Structure_oM_PanelType.Slab, description='Defines what type of element this property will be used. Used by some analysis packages.')
