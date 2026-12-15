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
from BH.oM.Geometry.Vector import Vector
from BH.oM.Spatial.Layouts.ILayout2D import ILayout2D
from BH.oM.Spatial.Layouts.ReferencePoint import ReferencePoint as Spatial_oM_ReferencePoint
from bhom_schema._support import Quantity


class MultiLinearLayout(BHoMObject, IImmutable, ILayout2D):
    """Linear distribution of points along multiple linear parallel axes, defined along a vector from one side of the perimeter of the host object to the other. 
    Starts by fitting in as many points as possible in the first layer, then generates a new one and repeats."""
    NumberOfPoints: int = Field(description='Number of points along the axis.')
    ParallelMinimumSpacing: Annotated[float, Quantity('Length', 'm')] = Field(description='Minimum distance between any two points in the layout along the axis layers.')
    PerpendicularMinimumSpacing: Annotated[float, Quantity('Length', 'm')] = Field(description='Minimum distance between any two layers.')
    Direction: Vector = Field(description='Direction of the axis. Vector should lie in the XY-plane, i.e. have a Z-coordinate equal to 0.')
    Offset: Annotated[float, Quantity('Length', 'm')] = Field(description='Offset of the linear layout in relation to the reference point, perpendicular to the Direction vector in the XY plane.\nA positive value will mean an offset towards the centre of the boundingbox of the host objects.')
    ReferencePoint: Spatial_oM_ReferencePoint = Field(description='Controls which point on the host element that should be used for the layout.')
