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

from BH.oM.Geometry.CoordinateSystem.Cartesian import Cartesian
from BH.oM.Geometry.ICurve import ICurve
from bhom_schema._support import Quantity, SchemaModel


class Arc(SchemaModel, ICurve):
    """A plane curve. A circular Arc, a curve, with a constant distance from a point, its centre, defined it the local angular domain between start and end angle."""
    CoordinateSystem: Cartesian = Field(default_factory=lambda: Cartesian(), description='Defines Arc centre equal to Origin of the CoordinateSystem, as well as the orientation of the Arc in three-dimensional space, equal to local xy-Plane of the CoordinateSystem.')
    Radius: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Distance from the CoordinateSystem.Origin to the any point on Arc.')
    StartAngle: Annotated[float, Quantity('Angle', 'rad')] = Field(default=0.0, description='Angle in radians to the start point from the local x-axis, counter clockwise around the local z-axis.')
    EndAngle: Annotated[float, Quantity('Angle', 'rad')] = Field(default=0.0, description='Angle in radians to the end point from the local x-axis, counter clockwise around the local z-axis.')
