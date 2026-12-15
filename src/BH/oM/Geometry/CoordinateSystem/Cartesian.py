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

from pydantic import Field

from BH.oM.Base.IImmutable import IImmutable
from BH.oM.Geometry.IGeometry import IGeometry
from BH.oM.Geometry.Point import Point
from BH.oM.Geometry.Vector import Vector
from bhom_schema._support import SchemaModel


class Cartesian(SchemaModel, IImmutable, IGeometry):
    """A three-dimensional Cartesian coordinate system, as defined by a set of mutually orthogonal unit vectors and a common origin point"""
    X: Vector = Field(default_factory=lambda: Vector(), description='Unit vector defining local x coordinate axis')
    Y: Vector = Field(default_factory=lambda: Vector(), description='Unit vector defining local y coordinate axis')
    Z: Vector = Field(default_factory=lambda: Vector(), description='Unit vector defining local z coordinate axis')
    Origin: Point = Field(default_factory=lambda: Point(), description='Location point in three-dimensional space defining (0,0,0) and the origin for each axis')
