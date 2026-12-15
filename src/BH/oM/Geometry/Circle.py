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

from BH.oM.Geometry.IBoundary import IBoundary
from BH.oM.Geometry.Point import Point
from BH.oM.Geometry.Vector import Vector
from bhom_schema._support import Quantity, SchemaModel


class Circle(SchemaModel, IBoundary):
    """A plane curve. Standard circle defining a curve of constant distance from a point, its Centre."""
    Centre: Point = Field(default_factory=lambda: Point(), description='Origin point defining location of the Circle in three-dimensional space.')
    Normal: Vector = Field(default_factory=lambda: Vector(), description='Vector perpendicular to the plane in which the Circle lies.')
    Radius: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Distance from the Centre to any point on Circle.')
