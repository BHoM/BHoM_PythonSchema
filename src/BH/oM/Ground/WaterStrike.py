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

from BH.oM.Base.BHoMObject import BHoMObject
from bhom_schema._support import Quantity


class WaterStrike(BHoMObject):
    """A water strike object containing the details of the water strike based on the AGS schema."""
    Id: str | None = Field(default=None, description='Location identifier relating the borehole to the strata (LOCA_ID).')
    Depth: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Depth to the initial water strike (WSTG_DPTH).')
    TimePostStrike: Annotated[float, Quantity('Time', 's')] = Field(default=0.0, description='The time after strike. Note the BHoM stores time in SI units (i.e. seconds) \n whereas this is defined in minutes in the AGS schema (WSTD_NMIN).')
    DepthPostStrike: Annotated[float, Quantity('Length', 'm')] = Field(default=0.0, description='Depth to water after TimePostStrike (WSTD_POST).')
    Remarks: str = Field(default='', description='General remarks for the investigation (WSTD_REM).')
    File: str = Field(default='', description='Associated file reference including instructions and photographs (FILE_FSET).')
