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
from BH.oM.MEP.Equipment.Parts.IPart import IPart


class Filter(BHoMObject, IPart):
    """Filters are devices that remove solid particles from a system"""
    Type: str = Field(default='', description='Type denotes the kind of filter (eg fiberglass, pleated, HEPA, washable, etc)')
    MERVRating: int = Field(default=0, description="MERV Rating is the Minimum Efficiency Rating Value which denotes the effectiveness of the filter's ability to trap small particles)")
    InitialPressureDrop: float = Field(default=0.0, description='Initial pressure drop describes the pressure drop across a new (unused) filter')
    ReplacementPressureDrop: float = Field(default=0.0, description='Replacement pressure drop describes the pressure drop across a used filter, and indicates that the filter should be replaced')
    Area: float = Field(default=0.0, description='Area indicates the face area of the filter in m2')
