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

from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Geometry.CoordinateSystem.Cartesian import Cartesian
from BH.oM.Physical.Reinforcement.IShapeCode import IShapeCode
from bhom_schema._support import Polymorphic


class Reinforcement(BHoMObject):
    """The physical reinforcement object containing the ShapeCode(and it's parameters), the diameter and coodinate system. This can be used with a number of Engine methods suchas Centreline and Length."""
    CoordinateSystem: Cartesian | None = Field(default=None, description='Position and orientation of the Reinforcement in Space. Refer to the description of the shape codes for how they relate to the coordinate system.')
    ShapeCode: Polymorphic[IShapeCode] | None = Field(default=None, description='The ShapeCode object containing the geometrical parameters of the reinforcement bar.')
