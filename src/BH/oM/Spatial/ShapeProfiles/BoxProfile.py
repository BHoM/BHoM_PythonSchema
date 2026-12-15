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
from BH.oM.Base.IImmutable import IImmutable
from BH.oM.Geometry.ICurve import ICurve
from BH.oM.Spatial.ShapeProfiles.IProfile import IProfile
from BH.oM.Spatial.ShapeProfiles.ShapeType import ShapeType
from bhom_schema._support import Polymorphic, Quantity


class BoxProfile(BHoMObject, IImmutable, IProfile):
    """Rectangular hollow profile with constant thickness and optional corner radii."""
    Shape: ShapeType
    Height: Annotated[float, Quantity('Length', 'm')] = Field(description='Full depth between the extreme fibres of the flanges.')
    Width: Annotated[float, Quantity('Length', 'm')] = Field(description='Full width between the extreme fibres of the webs.')
    Thickness: Annotated[float, Quantity('Length', 'm')] = Field(description='Thickness of both webs and flanges.')
    OuterRadius: Annotated[float, Quantity('Length', 'm')] = Field(description='Corner radius for all four corners of the outer bounding rectangle.')
    InnerRadius: Annotated[float, Quantity('Length', 'm')] = Field(description='Corner radius for all four corners of the inner void rectangle.')
    Edges: list[Polymorphic[ICurve]] = Field(description='Edge curves that matches the dimensions in the global XY-plane.')
