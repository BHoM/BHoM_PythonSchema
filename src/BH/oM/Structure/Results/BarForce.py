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

from BH.oM.Analytical.Results.IResultItem import IResultItem
from BH.oM.Structure.Results.BarResult import BarResult
from bhom_schema._support import Quantity


class BarForce(BarResult, IResultItem):
    """Resulting section forces in local coordinates along the bar."""
    FX: Annotated[float, Quantity('Force', 'N')] = Field(description='Axial force along the local x-axis. Positive for tension, negative for compression.')
    FY: Annotated[float, Quantity('Force', 'N')] = Field(description='Shear force along the local y-axis. Generally minor axis shear force.')
    FZ: Annotated[float, Quantity('Force', 'N')] = Field(description='Shear force along the local z-axis. Generally major axis shear force.')
    MX: Annotated[float, Quantity('Moment', 'N.m')] = Field(description='Torsional moment.')
    MY: Annotated[float, Quantity('Moment', 'N.m')] = Field(description='Bending moment about the local y-axis. Generally major axis bending moment.')
    MZ: Annotated[float, Quantity('Moment', 'N.m')] = Field(description='Bending moment about the local z-axis. Generally minor axis bending moment.')
