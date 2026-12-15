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


class VoidedISectionProfile(BHoMObject, IImmutable, IProfile):
    """I-shaped profile with parallel flanges with equal thickness, with an opening in the web."""
    Shape: ShapeType
    Height: Annotated[float, Quantity('Length', 'm')] = Field(description='Full depth between the extreme fibres of the flanges.')
    OpeningHeight: Annotated[float, Quantity('Length', 'm')] = Field(description='Height of opening through centre of the web.')
    HeightTSection: Annotated[float, Quantity('Length', 'm')] = Field(description='Height of the T section at each end of the opening.')
    Width: Annotated[float, Quantity('Length', 'm')] = Field(description='Full width of both flanges between the extreme fibres of the flanges.')
    WebThickness: Annotated[float, Quantity('Length', 'm')]
    FlangeThickness: Annotated[float, Quantity('Length', 'm')] = Field(description='Thickness of both flanges.')
    RootRadius: Annotated[float, Quantity('Length', 'm')] = Field(description='Fillet radius between inner face of the flanges and faces of the web.')
    ToeRadius: Annotated[float, Quantity('Length', 'm')] = Field(description='Fillet radius at the end of the flanges. Value need to be smaller or equal than the flange thickness.')
    Edges: list[Polymorphic[ICurve]] = Field(description='Edge curves that matches the dimensions in the global XY-plane.')
