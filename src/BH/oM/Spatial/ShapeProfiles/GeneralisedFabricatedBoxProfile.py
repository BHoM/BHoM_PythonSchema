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


class GeneralisedFabricatedBoxProfile(BHoMObject, IImmutable, IProfile):
    """Rectangular hollow profile that allows for different thicknesses of the webs, top flange and bottom flange as well as defined outstands of the top and bottom flange"""
    Shape: ShapeType
    Height: Annotated[float, Quantity('Length', 'm')] = Field(description='Full depth between the extreme fibres of the flanges.')
    Width: Annotated[float, Quantity('Length', 'm')] = Field(description='Width between the extreme fibres of the webs, excluding corbel widths.')
    WebThickness: Annotated[float, Quantity('Length', 'm')]
    TopFlangeThickness: Annotated[float, Quantity('Length', 'm')]
    BotFlangeThickness: Annotated[float, Quantity('Length', 'm')]
    TopLeftCorbelWidth: Annotated[float, Quantity('Length', 'm')] = Field(description='The additional width added to the left side of the top flange, measured from the outside edge of the web.')
    TopRightCorbelWidth: Annotated[float, Quantity('Length', 'm')] = Field(description='The additional width added to the right side of the top flange, measured from the outside edge of the web.')
    BotLeftCorbelWidth: Annotated[float, Quantity('Length', 'm')] = Field(description='The additional width added to the left side of the bottom flange, measured from the outside edge of the web.')
    BotRightCorbelWidth: Annotated[float, Quantity('Length', 'm')] = Field(description='The additional width added to the right side of the bottom flange, measured from the outside edge of the web.')
    Edges: list[Polymorphic[ICurve]] = Field(description='Edge curves that matches the dimensions in the global XY-plane.')
