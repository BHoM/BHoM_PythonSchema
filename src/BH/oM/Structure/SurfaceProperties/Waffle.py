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
from BH.oM.Structure.SurfaceProperties.PanelType import PanelType as Structure_oM_PanelType
from bhom_schema._support import Polymorphic, Quantity


class Waffle(BHoMObject, ISurfaceProperty):
    """Property for 2D analytical elements, made up of a slab on top of parallel ribs running in two directions, all sharing the same material."""
    Name: str | None = Field(default=None, description='A unique Name is required for some structural packages to create and identify the object.')
    Thickness: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='The thickness of the slab sitting on top of the ribs.')
    Material: Polymorphic[IMaterialFragment] | None = Field(default=None, description='Homogenous structural material throughout the full thickness of the element.')
    TotalDepthX: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Total depth measured from the bottom of the ribs in local x-direction to the top of the slab.')
    TotalDepthY: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Total depth meassured from the bottom of the ribs in local y-direction to the top of the slab.')
    StemWidthX: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Width of each rib in local x-direction.')
    StemWidthY: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Width of each rib in local y-direction.')
    SpacingX: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Centre-Centre distance between the ribs running in local x-direction.')
    SpacingY: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Centre-Centre distance between the ribs running in local y-direction.')
    PanelType: Structure_oM_PanelType = Field(default=Structure_oM_PanelType.Slab, description='Defines what type of element this property will be used. Used by some analysis packages.')
