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

from BH.oM.Acoustic.Frequency import Frequency
from BH.oM.Base.BHoMObject import BHoMObject
from BH.oM.Geometry.Point import Point
from BH.oM.Geometry.Vector import Vector


class Speaker(BHoMObject):
    Location: Point = Field(default_factory=lambda: Point())
    Direction: Vector = Field(default_factory=lambda: Vector())
    EmissiveLevel: float = 100.0
    Category: str = 'Omni'
    SpeakerID: int = 0
    Gains: dict[Frequency, float] = Field(default_factory=dict)
    Directivity: dict[Frequency, list[list[float]]] = Field(default_factory=dict)
