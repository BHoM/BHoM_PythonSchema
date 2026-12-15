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


class Ellipse(SchemaModel, IBoundary):
    """A plane curve. A standard ellipse defining a curve of constant combined distance around two foci.
    The larger of the two radii defines the major axis of the Ellipse, and the line along which the two foci lie."""
    Centre: Point = Field(default_factory=lambda: Point(), description='Origin point defining location of the Ellipse in three-dimensional space.')
    Axis1: Vector = Field(default_factory=lambda: Vector(), description='Together with Axis2 defines orientation in three-dimensional space. Direction only, and not magnitude, matters.')
    Axis2: Vector = Field(default_factory=lambda: Vector(), description='Together with Axis1 defines orientation in three-dimensional space. Direction only, and not magnitude, matters.')
    Radius1: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Distance from the Centre to a point on the Ellipse along Axis1.')
    Radius2: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Distance from the Centre to a point on the Ellipse along Axis2.')
