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

from BH.oM.Architecture.Theatron.ActivityArea import ActivityArea as Architecture_oM_ActivityArea
from BH.oM.Architecture.Theatron.StadiaType import StadiaType
from BH.oM.Base.BHoMObject import BHoMObject


class StadiaParameters(BHoMObject):
    StructBayWidth: float = 0.0
    CornerRadius: float = 0.0
    SideBound: float = 0.0
    EndBound: float = 0.0
    SideRadius: float = 0.0
    EndRadius: float = 0.0
    TheatronRadius: float = 0.0
    NumCornerBays: int = 0
    TypeOfBowl: StadiaType = StadiaType.Undefined
    CornerFraction: float = 0.0
    ActivityArea: Architecture_oM_ActivityArea = Field(default_factory=lambda: Architecture_oM_ActivityArea())
    PitchLength: float = 0.0
    PitchWidth: float = 0.0
