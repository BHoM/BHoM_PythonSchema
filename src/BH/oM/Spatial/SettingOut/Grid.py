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
from BH.oM.Dimensional.IElement1D import IElement1D
from BH.oM.Geometry.ICurve import ICurve
from bhom_schema._support import Polymorphic


class Grid(BHoMObject, IElement1D):
    """An individual Grid 'line' - can be curved or free-form as well as simple linear line segments. 
    Useful for coordination and setting out of spatial objects for transdisciplinary workflows."""
    Name: str = Field(default='', description='The Grid Reference, ID or text based identifier.')
    Curve: Polymorphic[ICurve] | None = Field(default=None, description="The centreline defining the Grid's path. Can be curved or linear.")
