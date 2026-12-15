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

from BH.oM.Structure.Results.BarResult import BarResult
from BH.oM.Structure.Results.IDisplacement import IDisplacement
from bhom_schema._support import Quantity


class BarDeformation(BarResult, IDisplacement):
    """Resulting local deformation of the Bar in local coordinates. This is disregarding rigid body motion and/or rotation of the Bar."""
    UX: Annotated[float, Quantity('Length', 'm')] = Field(description='Local deformation of the Bar along the local x-axis. Local axial deformation of the Bar.')
    UY: Annotated[float, Quantity('Length', 'm')] = Field(description='Local deformation of the Bar along the local y-axis. Generally minor axis deformation.')
    UZ: Annotated[float, Quantity('Length', 'm')] = Field(description='Local deformation of the Bar along the local z-axis. Generally major axis deformation.')
    RX: Annotated[float, Quantity('Angle', 'rad')] = Field(description='Localised rotation of the Bar about the local x-axis. Twist of the Bar.')
    RY: Annotated[float, Quantity('Angle', 'rad')] = Field(description='Localised rotation of the Bar about the local y-axis. Generally major axis rotation.')
    RZ: Annotated[float, Quantity('Angle', 'rad')] = Field(description='Localised rotation of the Bar about the local z-axis. Generally minor axis rotation.')
