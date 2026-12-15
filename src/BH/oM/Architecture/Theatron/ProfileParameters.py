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

from BH.oM.Architecture.Theatron.SuperRiserParameters import SuperRiserParameters as Architecture_oM_SuperRiserParameters
from BH.oM.Architecture.Theatron.VomitoryParameters import VomitoryParameters as Architecture_oM_VomitoryParameters
from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Humans.ViewQuality.EyePositionParameters import EyePositionParameters as Humans_oM_EyePositionParameters


class ProfileParameters(BHoMObject):
    StartX: float = 0.0
    StartZ: float = 0.0
    RowWidth: float = 0.0
    TargetCValue: float = 0.0
    NumRows: int = 0
    SeatWidth: float = 0.0
    BoardHeight: float = 0.0
    RiserHeightRounding: float = 0.0
    VomitoryParameters: Architecture_oM_VomitoryParameters = Field(default_factory=lambda: Architecture_oM_VomitoryParameters())
    SuperRiserParameters: Architecture_oM_SuperRiserParameters = Field(default_factory=lambda: Architecture_oM_SuperRiserParameters())
    EyePositionParameters: Humans_oM_EyePositionParameters = Field(default_factory=lambda: Humans_oM_EyePositionParameters())
