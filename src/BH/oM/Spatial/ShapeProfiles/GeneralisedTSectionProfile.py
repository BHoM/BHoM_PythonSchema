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


class GeneralisedTSectionProfile(BHoMObject, IImmutable, IProfile):
    """T-shaped profile that allows for different outsand widths and thicknesses. Outstands with different thicknesses are aligned by their top edge.
    The full width of the top flange can be calculated as LeftOutstandWidth + WebThickness + RightOutstandWidth."""
    Shape: ShapeType
    Height: Annotated[float, Quantity('Length', 'm')] = Field(description='Full depth between the extreme fibre of the outstand and the web.')
    WebThickness: Annotated[float, Quantity('Length', 'm')]
    LeftOutstandWidth: Annotated[float, Quantity('Length', 'm')] = Field(description='Outstand width on the left side, measured from the outside edge of the web.')
    LeftOutstandThickness: Annotated[float, Quantity('Length', 'm')]
    RightOutstandWidth: Annotated[float, Quantity('Length', 'm')] = Field(description='Outstand width on the right side, measured from the outside edge of the web.')
    RightOutstandThickness: float
    MirrorAboutLocalY: bool = Field(description='If true, the section is mirrored about its local y-axis, resulting in upside down T-shape.')
    Edges: list[Polymorphic[ICurve]] = Field(description='Edge curves that matches the dimensions in the global XY-plane.')
