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
from BH.oM.Ground.IBoreholeProperty import IBoreholeProperty


class Methodology(BHoMObject, IBoreholeProperty):
    """Methodology for the borehole, remarks and comments (e.g. for termination)."""
    Type: str = Field(default='', description='Type of activity (LOCA_TYPE).')
    Status: str = Field(default='', description='Status of information relating to this positio (LOCA_STAT).')
    Remarks: str = Field(default='', description='General remarks for the investigation (LOCA_REM).')
    Purpose: str = Field(default='', description='Purpose of the activity (LOCA_PURP).')
    Termination: str = Field(default='', description='Reason for activity termination (LOCA_TERM).')
