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
from BH.oM.Geometry.ISolid import ISolid
from bhom_schema._support import Quantity, SchemaModel


class Cuboid(SchemaModel, ISolid):
    """A polyhedron. Standard cuboid consisting of six right-angled quadrilateral faces."""
    CoordinateSystem: Cartesian = Field(default_factory=lambda: Cartesian(), description='Defines both the Cuboid centre as the CoordinateSystem Origin, as well as the orientation in three-dimensional space.')
    Length: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Dimension in the local x-axis. The Cuboid will have one face at a distance of Length/2 from the centre along the positive local x-axis and, one face at a distance of Length/2 from the centre along the negative local x-axis.')
    Depth: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Dimension in the local y-axis. The Cuboid will have one face at a distance of Depth/2 from the centre along the positive local y-axis and, one face at a distance of Depth/2 from the centre along the negative local y-axis.')
    Height: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Dimension in the local z-axis. The Cuboid will have one face at a distance of Height/2 from the centre along the positive local z-axis and, one face at a distance of Height/2 from the centre along the negative local z-axis.')
