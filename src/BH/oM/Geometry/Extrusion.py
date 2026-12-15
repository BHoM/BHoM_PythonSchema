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

from BH.oM.Geometry.ICurve import ICurve
from BH.oM.Geometry.ISurface import ISurface
from BH.oM.Geometry.Line import Line
from BH.oM.Geometry.Vector import Vector
from bhom_schema._support import Polymorphic, Quantity, SchemaModel


class Extrusion(SchemaModel, ISurface):
    """A constant cross section surface, defined by a single profile curve and a linear axis."""
    Curve: Polymorphic[ICurve] = Field(default_factory=lambda: Line(), description='The Extrusion profile curve defining the constant cross sectional shape. Idential curves can be recreated at any point along the Extrusion axis through intersection with the Surface.')
    Direction: Annotated[Vector, Quantity('Length', 'm')] = Field(default_factory=lambda: Vector(), description='The axis along which to translate the profile curve. The Vector magnitude determining the Extrusion length.')
    Capped: bool = Field(default=True, description='Defines the Extrusion as closed and therfore a solid volume.')
