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
from BH.oM.Structure.Results.IBarDisplacement import IBarDisplacement
from bhom_schema._support import Quantity


class BarDisplacement(BarResult, IBarDisplacement):
    """Resulting total displacements in global coordinates along the bar."""
    UX: Annotated[float, Quantity('Length', 'm')] = Field(description='Total displacement along the global X-axis.')
    UY: Annotated[float, Quantity('Length', 'm')] = Field(description='Total displacement along the global Y-axis.')
    UZ: Annotated[float, Quantity('Length', 'm')] = Field(description='Total displacement along the global Z-axis.')
    RX: Annotated[float, Quantity('Angle', 'rad')] = Field(description='Total rotation about the global X-axis.')
    RY: Annotated[float, Quantity('Angle', 'rad')] = Field(description='Total rotation about the global Y-axis.')
    RZ: Annotated[float, Quantity('Angle', 'rad')] = Field(description='Total rotation about the global Z-axis.')
